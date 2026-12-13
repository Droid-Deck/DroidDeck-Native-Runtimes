"""Build the reusable SDL2 host without downloading any game APKs."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from android import HOST, IMAGE, IMAGE_SHA, X11, digest, download, package


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--cache", type=Path, default=Path.home() / ".cache/droiddeck-android")
    cli.add_argument("--out", type=Path, default=Path("dist"))
    args = cli.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    image = download(IMAGE, IMAGE_SHA, args.cache)
    ndk = Path(os.environ["ANDROID_NDK_HOME"]) / "toolchains/llvm/prebuilt/linux-x86_64"
    cxx = ndk / "sysroot/usr/lib/aarch64-linux-android/libc++_shared.so"
    if b" T __cxa_init_primary_exception" not in subprocess.check_output([ndk / "bin/llvm-nm", "-D", cxx]):
        raise ValueError("use Android NDK 30")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        subprocess.run(["tar", "--zstd", "-xf", image, "-C", work, "usr/lib"], check=True)
        libs = work / "lib"
        libs.mkdir()
        names = [*X11, "libSDL2.so"]
        for name in names:
            shutil.copyfile(work / "usr/lib" / name, libs / name)
        subprocess.run([ndk / "bin/aarch64-linux-android30-clang", HOST / "sdlhost.c",
                        "-DSHARED_HOST", "-Wl,--export-dynamic", "-ldl", "-o", work / "sdl-host"], check=True)
        for variant in ("bionic-sdl2", "bionic-sdl2-cxx", "bionic-sdl2-passage"):
            if variant.endswith("-cxx"):
                shutil.copyfile(cxx, libs / cxx.name)
                names.append(cxx.name)
            if variant.endswith("-passage"):
                subprocess.run([ndk / "bin/aarch64-linux-android30-clang", HOST / "sdlhost.c",
                                "-DSHARED_HOST", "-DPASSAGE_ASSETS", "-Wl,--export-dynamic",
                                "-ldl", "-o", work / "sdl-host"], check=True)
            archive = args.out / (variant + "-v1.tar.gz")
            package(work, ["sdl-host", *["lib/" + n for n in names]], work / archive.name)
            shutil.move(work / archive.name, archive)
            print(json.dumps(dict(id=variant, version="1", asset=archive.name, sha256=digest(archive),
                                  engine="sdl-host", libraries=names)))


if __name__ == "__main__":
    main()
