"""Inspect one local APK or release zip without loading any of its libraries."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile

if __package__:
    from .android import STORAGE, digest
else:
    from android import STORAGE, digest

ENTRY = set(("LinkGameLogicDLL SDL_main main android_main ANativeActivity_onCreate "
             "GameActivity_onCreate JNI_OnLoad retro_run retro_init GodotMain UnityMain "
             "love_main Java_org_libsdl_app_SDLActivity_nativeRunMain").split())
CALLS = ("SDL_Android", "SDL_GetAndroid", "SDL_ShowAndroid", "SDL_SetAndroid",
         "ANativeWindow_", "AAssetManager_")
ASSETS = (".pck", ".love", ".xnb", ".dll", ".pak", ".rpa", ".obb", ".zip", ".jar", ".win", ".wasm")


def symbols(path, kind):
    out = subprocess.check_output(["llvm-nm", "-D", kind, path], text=True, timeout=60)
    return {line.split()[-1].split("@")[0] for line in out.splitlines()
            if line.split() and line.split()[-1].startswith("SDL_")}


def inspect_elf(data, path):
    if data[:6] != b"\x7fELF\x02\x01" or data[18:20] != b"\xb7\x00":
        return None
    path.write_bytes(data)
    output = subprocess.check_output(["readelf", "-Wd", "--dyn-syms", path], text=True,
                                     errors="replace", timeout=60, env=dict(os.environ, LC_ALL="C"))
    needed = sorted(set(re.findall(r"\(NEEDED\).*?\[([^]]+)\]", output)))
    exports = set(re.findall(r"\b(?:GLOBAL|WEAK)\s+(?:DEFAULT|PROTECTED)\s+\d+\s+(\S+)", output))
    imports = set(re.findall(r"\bUND\s+([\w]+)", output))
    result = dict(size=len(data), sha256=hashlib.sha256(data).hexdigest(), needed=needed,
                  entry=sorted(exports & ENTRY), jni=sum(s.startswith("Java_") for s in exports),
                  android_calls=sorted(s for s in imports if s.startswith(CALLS)),
                  sdl_imports=sum(s.startswith("SDL_") for s in imports))
    return {k: v for k, v in result.items() if v or k == "needed"}


def scan(path, work, provided=None, outer=True):
    libs, missing = {}, {}
    abis, assets, nested = set(), set(), []
    with zipfile.ZipFile(path) as z:
        for m in z.infolist():
            name = m.filename
            if name.lower().endswith(".apk") and m.file_size < 1024**3:
                nested.append(m)
            if name.startswith("assets/") and name.lower().endswith(ASSETS):
                assets.add(name.rsplit(".", 1)[1].lower())
            match = re.fullmatch(r"lib/([^/]+)/([\w.+-]+\.so)", name)
            if not match:
                continue
            abis.add(match[1])
            if match[1] != "arm64-v8a":
                continue
            if m.file_size > 1024**3 or len(libs) >= 2048 or match[2] in libs:
                raise ValueError("oversized or duplicate library set")
            file = work / "lib.so"
            elf = inspect_elf(z.read(m), file)
            if elf:
                libs[match[2]] = elf
                if provided and match[2] != "libSDL2.so":
                    missing[match[2]] = sorted(symbols(file, "--undefined-only") - provided)
        if not libs and outer:
            for m in sorted(nested, key=lambda i: "arm64" not in i.filename.lower()):
                apk = work / "nested.apk"
                apk.write_bytes(z.read(m))
                row = scan(apk, work, provided, False)
                if row["libraries"]:
                    return dict(row, member=m.filename, member_sha256=digest(apk))
    row = dict(abis=sorted(abis), asset_types=sorted(assets), libraries=libs)
    if provided:
        checked = sorted(n for n, lib in libs.items() if "SDL_main" in lib.get("entry", [])
                         and "libSDL2.so" in lib["needed"] and not lib.get("jni")
                         and set(lib.get("android_calls", [])) <= provided)
        if checked:
            row["sdl_checked"] = checked
            for n, absent in missing.items():
                if absent:
                    libs[n]["missing_sdl"] = absent
    return row


def inspect(path, sdl=None):
    with tempfile.TemporaryDirectory() as tmp:
        provided = symbols(sdl, "--defined-only") | STORAGE if sdl else None
        return dict(sha256=digest(path), bytes=path.stat().st_size, **scan(path, Path(tmp), provided))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--sdl", type=Path, help="X11 Bionic libSDL2.so for symbol comparison")
    args = parser.parse_args()
    print(json.dumps(inspect(args.archive, args.sdl), indent=2, sort_keys=True))
