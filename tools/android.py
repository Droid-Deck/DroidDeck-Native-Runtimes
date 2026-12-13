"""Build local, experimental Bionic SDL2 packages from inspected Android releases."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

if __package__:
    from .build import package
    from .catalog import ROOT
else:
    from build import package
    from catalog import ROOT

RELEASES = ROOT / "catalog/android-releases.json"
HOST = ROOT / "recipes/358360/bionic"
IMAGE = "https://github.com/The412Banner/winlator-contents/releases/download/base-assets-v1/imagefs.tar.zst"
IMAGE_SHA = "7838756e6a05c91afff68f4bf12aa2780f815877753f8dd354e203e99b9caf8a"
SYSTEM = set("libc.so libm.so libdl.so liblog.so libz.so libandroid.so libstdc++.so libEGL.so "
             "libGLESv1_CM.so libGLESv2.so libGLESv3.so libOpenSLES.so libjnigraphics.so "
             "libnativewindow.so libaaudio.so libvulkan.so".split())
X11 = "libX11.so libX11.so.6 libXau.so.6 libXext.so libXext.so.6 libXfixes.so libXi.so " \
      "libXrandr.so libXrender.so.1 libandroid-sysvshm.so libiconv.so libxcb.so.1".split()
STORAGE = {"SDL_AndroidGetExternalStoragePath", "SDL_AndroidGetInternalStoragePath",
           "SDL_AndroidGetExternalStorageState"}


def plan(row):
    """Return the entry library and APK dependencies, excluding the replaced SDL2."""
    if not re.fullmatch(r"(?:db:)?[a-z0-9][a-z0-9-]*", row["id"]):
        return None
    targets = row.get("sdl_checked", [])
    if len(targets) != 1 or row.get("checksum_source") != "github":
        return None
    libs = row["libraries"]
    entry = targets[0]
    core = libs[entry]
    # Small bootstrap libraries often load another engine dynamically.
    # Hold these for per-port review instead of shipping just a launcher.
    if core["size"] < 64 * 1024 or not core.get("sdl_imports"):
        return None
    if "SDL_main" not in core.get("entry", []) or "libSDL2.so" not in core["needed"] or core.get("jni"):
        return None
    pending = [entry]
    selected = set()
    while pending:
        name = pending.pop()
        if name in SYSTEM or name == "libSDL2.so" or name in selected:
            continue
        if name not in libs or name in X11 or not re.fullmatch(r"lib[\w.+-]+\.so", name):
            return None
        lib = libs[name]
        if lib.get("missing_sdl") or set(lib.get("android_calls", [])) - STORAGE:
            return None
        selected.add(name)
        pending.extend(lib["needed"])
    return entry, sorted(selected)


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def download(url, sha, cache):
    if not re.fullmatch("[0-9a-f]{64}", sha) or not url.startswith("https://github.com/"):
        raise ValueError("invalid archive pin")
    dest = cache / sha
    if not dest.exists():
        with tempfile.NamedTemporaryFile(dir=cache, delete=False) as tmp:
            path = Path(tmp.name)
        try:
            subprocess.run(["curl", "-fsSL", "--proto", "=https", "--retry", "2", "--max-time", "300",
                            "--max-filesize", "2147483648", "-o", path, url], check=True)
            if digest(path) != sha:
                raise ValueError("upstream release changed")
            path.replace(dest)
        finally:
            path.unlink(missing_ok=True)
    if digest(dest) != sha:
        raise ValueError("cached archive checksum mismatch")
    return dest


def extract(row, archive, libs, names):
    if "member" in row:
        nested = libs.parent / "source.apk"
        with zipfile.ZipFile(archive) as z:
            member = z.getinfo(row["member"])
            if member.file_size > 1024**3:
                raise ValueError("nested APK too large")
            with z.open(member) as src, nested.open("xb") as dst:
                shutil.copyfileobj(src, dst)
        if digest(nested) != row["member_sha256"]:
            raise ValueError("unexpected nested APK")
        archive = nested
    with zipfile.ZipFile(archive) as z:
        for name in names:
            member = z.getinfo("lib/arm64-v8a/" + name)
            expected = row["libraries"][name]
            if member.file_size != expected["size"] or member.file_size > 512 * 1024**2:
                raise ValueError("invalid library size")
            path = libs / name
            with z.open(member) as src, path.open("xb") as dst:
                shutil.copyfileobj(src, dst)
            if digest(path) != expected["sha256"]:
                raise ValueError("unexpected APK library")


def passage_assets(archive, dest):
    """Stage only Passage's local APK resources, outside the runtime archive."""
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as z, tempfile.TemporaryDirectory(dir=dest) as tmp:
        assets = Path(tmp) / "assets"
        files = [m for m in z.infolist() if re.fullmatch(
            r"assets/(graphics|music)/[A-Za-z]+[.]tga", m.filename)]
        if len(files) != 11 or sum(m.file_size for m in files) > 1024**2:
            raise ValueError("unexpected Passage resources")
        for member in files:
            path = Path(tmp) / member.filename
            path.parent.mkdir(exist_ok=True, parents=True)
            with path.open("xb") as f:
                f.write(z.read(member))
            path.chmod(0o444)
        if (dest / "assets").exists():
            raise FileExistsError("Passage assets already staged")
        assets.rename(dest / "assets")


def build(row, out, cache, data_dir=None):
    selected = plan(row)
    if not selected:
        raise ValueError("No checked SDL2 packaging plan for this release")
    entry, names = selected
    compiler = Path(os.environ["ANDROID_NDK_HOME"]) / "toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android30-clang"
    if not compiler.is_file():
        raise ValueError("set ANDROID_NDK_HOME to the Linux NDK root")
    cache.mkdir(parents=True, exist_ok=True)
    out.mkdir(parents=True, exist_ok=True)
    image = download(IMAGE, IMAGE_SHA, cache)
    archive = download(row["url"], row["sha256"], cache)
    if data_dir is not None:
        if row["id"] != "passage-android":
            raise ValueError("only Passage has a local asset adapter")
        passage_assets(archive, data_dir)
    with tempfile.TemporaryDirectory(dir=out) as temp:
        work = Path(temp).resolve()
        libs = work / "lib"
        libs.mkdir()
        extract(row, archive, libs, names)
        subprocess.run(["tar", "--zstd", "-xf", image, "-C", work, "usr/lib"], check=True)
        for name in [*X11, "libSDL2.so"]:
            shutil.copyfile(work / "usr/lib" / name, libs / name)
        # These APKs resolve C++ ABI symbols through the original SDL library.
        flags = []
        if row["id"] in {"system-shock", "passage-android", "zeusdroid"} and "libc++_shared.so" not in names:
            runtime = compiler.parent.parent / "sysroot/usr/lib/aarch64-linux-android/libc++_shared.so"
            if row["id"] == "zeusdroid":
                symbols = subprocess.check_output([compiler.parent / "llvm-nm", "-D", runtime])
                if b" T __cxa_init_primary_exception" not in symbols:
                    raise ValueError("Zeus requires a newer C++ runtime, use Android NDK 30")
            shutil.copyfile(runtime, libs / runtime.name)
            names.append(runtime.name)
            flags = ["-Wl,--no-as-needed", "-lc++_shared", "-Wl,--as-needed"]
        if row["id"] == "passage-android":
            flags.append("-DPASSAGE_ASSETS")
        subprocess.run([compiler, HOST / "sdlhost.c", '-DGAME_LIBRARY="' + entry + '"', *flags,
                        "-Wl,--export-dynamic", "-ldl", "-o", work / "sdl-host"], check=True)
        filename = row["id"].replace(":", "-") + "-" + row["sha256"][:12] + ".tar.gz"
        package(work, ["sdl-host", *["lib/" + n for n in [*names, *X11, "libSDL2.so"]]], work / filename)
        (work / filename).replace(out / filename)
        print(digest(out / filename), filename)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("id", nargs="?", help="listing ID, omit to list available SDL2 builds")
    cli.add_argument("--repo", help="owner/repo when a listing has multiple ports")
    cli.add_argument("--out", type=Path, default=ROOT / "dist")
    cli.add_argument("--data-dir", type=Path, help="stage Passage assets separately for local use")
    cli.add_argument("--cache", type=Path, default=Path.home() / ".cache/droiddeck-android")
    args = cli.parse_args()
    rows = [r for r in json.loads(RELEASES.read_text(encoding="utf8")) if plan(r)]
    if not args.id:
        for r in rows:
            print(r["id"], r["repo"], r["sdl_checked"][0])
        return
    matches = [r for r in rows if r["id"] == args.id and (not args.repo or r["repo"] == args.repo)]
    if len(matches) != 1:
        cli.error("expected exactly one checked port, list options with no arguments and select --repo")
    build(matches[0], args.out, args.cache, args.data_dir)


if __name__ == "__main__":
    main()
