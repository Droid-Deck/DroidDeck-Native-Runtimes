#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
out=$(realpath -m "${1:?provide output directory}")
ndk=${ANDROID_NDK_HOME:?set ANDROID_NDK_HOME to Android NDK 27.2.12479018}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
curl -fsSL --retry 3 https://github.com/skynettx/raptor/releases/download/v0.8.2/raptor-0.8.2-android.apk -o game.apk
echo "ee9965da56eb3a8e69c71bbebbc56a35ab1e087a6076b686eee76f913531114f  game.apk" | sha256sum -c -
curl -fsSL --retry 3 https://github.com/The412Banner/winlator-contents/releases/download/base-assets-v1/imagefs.tar.zst -o imagefs.tar.zst
echo "7838756e6a05c91afff68f4bf12aa2780f815877753f8dd354e203e99b9caf8a  imagefs.tar.zst" | sha256sum -c -
tar --zstd -xf imagefs.tar.zst usr/lib
mkdir -p pkg/lib
unzip -p game.apk lib/arm64-v8a/libraptor.so > pkg/lib/libraptor.so
echo "1cbe25e00206ff383a30f0d03509acd0b5eaf13d3ac0fe50598e6e0be40c082f  pkg/lib/libraptor.so" | sha256sum -c -
install -m644 usr/lib/libSDL2-2.0.so pkg/lib/libSDL2.so
for lib in libX11.so libX11.so.6 libXau.so.6 libXext.so libXext.so.6 libXfixes.so libXi.so libXrandr.so libXrender.so.1 libandroid-sysvshm.so libiconv.so libxcb.so.1; do
    install -m644 "usr/lib/$lib" "pkg/lib/$lib"
done
"$ndk/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android30-clang" \
    "$here/sdlhost.c" -Wl,--export-dynamic -ldl -o pkg/sdl-host
PYTHONPATH="$here/../../.." python3 -c 'from pathlib import Path
from tools.build import package
package(Path("pkg"), ["sdl-host", *["lib/" + p.name for p in Path("pkg/lib").iterdir()]], Path("runtime.tar.gz"))'
mkdir -p "$out"
cp runtime.tar.gz "$out/358360-android-arm64.tar.gz"
sha256sum "$out/358360-android-arm64.tar.gz"
