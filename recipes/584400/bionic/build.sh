#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
dd=$(realpath "${1:?provide path to DroidDeck checkout}")
out=$(realpath -m "${2:?provide output directory}")
ndk=${ANDROID_NDK_HOME:?set ANDROID_NDK_HOME to Android NDK 27.2.12479018}
export PATH="$ndk/toolchains/llvm/prebuilt/linux-x86_64/bin:$PATH"
export SOURCE_DATE_EPOCH=1704067200
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"

fetch() {
    if [[ -n ${DD_CACHE:-} && -f "$DD_CACHE/$1" ]]; then
        cp "$DD_CACHE/$1" "$1"
    else
        curl -fsSL --retry 3 "$2" -o "$1"
    fi
    echo "$3  $1" | sha256sum -c -
}

upstream=https://github.com/awkto/sonicmania-mobile
fetch imagefs.tar.zst https://github.com/The412Banner/winlator-contents/releases/download/base-assets-v1/imagefs.tar.zst 7838756e6a05c91afff68f4bf12aa2780f815877753f8dd354e203e99b9caf8a
fetch libsdl2-dev.deb https://ports.ubuntu.com/ubuntu-ports/pool/universe/libs/libsdl2/libsdl2-dev_2.32.10+dfsg-6_arm64.deb a4ead34ea9fa5a815f46477fff6766be6e46f9fd9128a5a9d1be80815a8a1da8
tar --zstd -xf imagefs.tar.zst usr/lib
dpkg-deb -x libsdl2-dev.deb headers
mkdir -p include pkg/lib
cp -r headers/usr/include/SDL2 include/
cp headers/usr/include/aarch64-linux-gnu/SDL2/_real_SDL_config.h include/SDL2/
git -c advice.detachedHead=false clone -q --depth 1 --branch v0.8.6 "$upstream.git" mobile
test "$(git -C mobile rev-parse HEAD)" = 00ab1171dc1af2984ee38e5ac79c13d49184e12b
engine=mobile/dependencies/RSDKv5
git -C mobile apply --directory=dependencies/RSDKv5 "$here/bionic.patch"
cp "$here/DroidDeck.cmake" "$here/SteamPad.cpp" "$engine/platforms/"
cmake -S "$engine" -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE="$ndk/build/cmake/android.toolchain.cmake" \
    -DCMAKE_C_FLAGS="-ffile-prefix-map=$work=." -DCMAKE_CXX_FLAGS="-ffile-prefix-map=$work=." \
    -DANDROID_ABI=arm64-v8a -DANDROID_PLATFORM=android-30 -DANDROID_STL=c++_static \
    -DPLATFORM=DroidDeck -DDD_ROOT="$PWD" -DCMAKE_BUILD_TYPE=Release -DRETRO_DISABLE_PLUS=ON \
    -DRETRO_MOD_LOADER=ON -DRETRO_REVISION=3
cmake --build build -j6
cp build/RSDKv5U pkg/mania-host
llvm-strip pkg/mania-host
tr -d '\r' < "$dd/app/src/main/cpp/fakeinput_steam.cpp" > fakeinput.cpp
tr -d '\r' < "$dd/tools/bionic-runtime/notag.c" > notag.c
echo "1a642c544dd21814ddbf9795fa1b30152550fe84792fb3ed96e56a06e059b084  fakeinput.cpp" | sha256sum -c -
echo "ac2b9e666005c406d6bc61b651c9b5ae11c654c29f26db78cafaee7d84b0d3e7  notag.c" | sha256sum -c -
aarch64-linux-android30-clang++ -shared -fPIC -O2 -Wno-attributes -pthread -std=c++17 -fno-exceptions fakeinput.cpp -ldl -static-libstdc++ -o pkg/lib/libfakeinput.so
aarch64-linux-android30-clang -shared -fPIC -O2 notag.c -ldl -o pkg/lib/libnotag.so
for lib in libSDL2-2.0.so libX11.so libX11.so.6 libXau.so.6 libXext.so libXext.so.6 libXfixes.so libXi.so libXrandr.so libXrender.so.1 libandroid-sysvshm.so libiconv.so libogg.so.0 libtheoradec.so.1 libxcb.so.1; do
    install -m644 "usr/lib/$lib" "pkg/lib/$lib"
done
mkdir -p "$out"
PYTHONPATH="$here/../../.." python3 -c 'from pathlib import Path
from tools.build import package
package(Path("pkg"), ["mania-host", *["lib/" + p.name for p in Path("pkg/lib").iterdir()]], Path("host.tar.gz"))'
cp host.tar.gz "$out/584400-host.tar.gz"
sha256sum "$out/584400-host.tar.gz"
if [[ ${3:-} == --host-only ]]; then exit 0; fi
fetch mania-mobile-0.8.6.apk "$upstream/releases/download/v0.8.6/mania-mobile-0.8.6.apk" a81ee23a201ad68938910ad99bbac5e221df0f3eb2b26c461cacdbe69b99e69d
unzip -p mania-mobile-0.8.6.apk lib/arm64-v8a/libGame.so > pkg/lib/libGame.so
echo "1013ee965658d032e743bb552216f152029a9d7b2e62a898c91dfb26319405fb  pkg/lib/libGame.so" | sha256sum -c -
PYTHONPATH="$here/../../.." python3 -c 'from pathlib import Path
from tools.build import package
package(Path("pkg"), ["mania-host", *["lib/" + p.name for p in Path("pkg/lib").iterdir()]], Path("full.tar.gz"))'
cp full.tar.gz "$out/584400-android-arm64.tar.gz"
sha256sum "$out/584400-android-arm64.tar.gz"
