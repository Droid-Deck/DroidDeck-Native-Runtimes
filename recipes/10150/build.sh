#!/usr/bin/env bash
set -euo pipefail

readonly PROTODROID_COMMIT=18ba66bd0945e405aaded0de5ff8848a8cd07932
readonly DXVK_COMMIT=c707d9026f33b6ab89639f154b6ac5f6326fa037
readonly ENGINE_DLL_SHA256=d331be205bdde99897952ee88261ab7e63c5c65e36a4660e2a367886a3537071
readonly SDL_VERSION=2.32.10+dfsg-6
readonly FFMPEG_VERSION=7:8.0.1-3ubuntu2
readonly FAUDIO_VERSION=26.01+dfsg-1
readonly STB_VERSION=0.0~git20250907.fede005+ds-1
readonly VULKAN_VERSION=1.4.341.0-1
readonly ZLIB_VERSION=1:1.3.dfsg+really1.3.1-1ubuntu3
readonly NDK_VERSION=27.2.12479018

die() { printf 'error: %s\n' "$*" >&2; exit 1; }
[[ $# == 2 ]] || die "usage: $0 GAME_INSTALL_DIR OUTPUT_DIR"
game_dir=$(realpath -e -- "$1") || die "game directory not found"
output_dir=$(realpath -m -- "$2")
[[ -d $game_dir && $output_dir != / && $output_dir != "$game_dir" ]] || die "invalid output directory"
[[ -f $game_dir/prototypeenginef.dll ]] || die "Steam's Prototype build 19788432 is required"
actual=$(sha256sum "$game_dir/prototypeenginef.dll" | cut -d ' ' -f1)
[[ $actual == "$ENGINE_DLL_SHA256" ]] || die "prototypeenginef.dll hash does not match supported build 19788432"

for tool in git curl xz python3 dpkg-deb meson ninja readelf aarch64-linux-gnu-gcc aarch64-linux-gnu-g++ aarch64-linux-gnu-ar aarch64-linux-gnu-strip; do
  command -v "$tool" >/dev/null || die "missing host build tool: $tool"
done
ndk_root=${ANDROID_NDK_ROOT:-${ANDROID_NDK_HOME:-"$HOME/android-sdk/ndk/$NDK_VERSION"}}
clang="$ndk_root/toolchains/llvm/prebuilt/linux-x86_64/bin/clang"
[[ -x $clang ]] || die "Android NDK $NDK_VERSION is required at $ndk_root"

repo_dir=$(cd -- "$(dirname -- "$0")" && pwd)
work=$(mktemp -d "${TMPDIR:-/tmp}/ddnative-prototype-build.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
mkdir -p "$work/sys" "$work/tools" "$work/pack/lib"
export SOURCE_DATE_EPOCH=1765584000

git -c advice.detachedHead=false clone -q --depth 1 --branch protodroid-v0.15 https://github.com/Nazatric/ProtoDroid.git "$work/engine"
[[ $(git -C "$work/engine" rev-parse HEAD) == "$PROTODROID_COMMIT" ]] || die "ProtoDroid source pin mismatch"
[[ -f $work/engine/build/recomp/native/part_0000.c ]] || die "pinned ProtoDroid revision is missing generated recomp sources"
git -c advice.detachedHead=false clone -q --depth 1 --branch v2.5.3 https://github.com/doitsujin/dxvk.git "$work/dxvk"
git -C "$work/dxvk" submodule update --init --recursive --depth 1
[[ $(git -C "$work/dxvk" rev-parse HEAD) == "$DXVK_COMMIT" ]] || die "DXVK source pin mismatch"

curl -fsSL https://ports.ubuntu.com/ubuntu-ports/dists/resolute/main/binary-arm64/Packages.xz -o "$work/main.xz"
curl -fsSL https://ports.ubuntu.com/ubuntu-ports/dists/resolute/universe/binary-arm64/Packages.xz -o "$work/universe.xz"
cat > "$work/fetch.py" <<'PY'
import concurrent.futures
import hashlib
import lzma
import pathlib
import subprocess
import sys

root = pathlib.Path(sys.argv[1])
needed = {
    "libsdl2-dev": sys.argv[2],
    "libsdl2-classic": sys.argv[2],
    "libsdl2-2.0-0": sys.argv[2],
    "libfaudio-dev": sys.argv[3],
    "libfaudio0": sys.argv[3],
    "libavcodec-dev": sys.argv[4],
    "libavcodec62": sys.argv[4],
    "libavformat-dev": sys.argv[4],
    "libavformat62": sys.argv[4],
    "libavutil-dev": sys.argv[4],
    "libavutil60": sys.argv[4],
    "libswresample-dev": sys.argv[4],
    "libswresample6": sys.argv[4],
    "libstb0t64": sys.argv[5],
    "libvulkan-dev": sys.argv[6],
    "zlib1g-dev": sys.argv[7],
    "zlib1g": sys.argv[7],
}
found = {}
for archive in ("main.xz", "universe.xz"):
    for paragraph in lzma.open(root / archive, "rt").read().split("\n\n"):
        fields = dict(line.split(": ", 1) for line in paragraph.splitlines() if ": " in line)
        name = fields.get("Package")
        if name in needed and fields.get("Version") == needed[name]:
            found[name] = fields
missing = set(needed) - set(found)
if missing:
    raise SystemExit("Pinned Ubuntu ARM64 packages unavailable: " + ", ".join(sorted(missing)))

def fetch(item):
    name, fields = item
    deb = root / (name + ".deb")
    subprocess.run(["curl", "-fsSL", "https://ports.ubuntu.com/ubuntu-ports/" + fields["Filename"], "-o", deb], check=True)
    digest = hashlib.sha256(deb.read_bytes()).hexdigest()
    if digest != fields["SHA256"]:
        raise SystemExit("Package checksum mismatch: " + name)
    subprocess.run(["dpkg-deb", "-x", deb, root / "sys"], check=True)

with concurrent.futures.ThreadPoolExecutor(5) as pool:
    list(pool.map(fetch, found.items()))
PY
python3 "$work/fetch.py" "$work" "$SDL_VERSION" "$FAUDIO_VERSION" "$FFMPEG_VERSION" "$STB_VERSION" "$VULKAN_VERSION" "$ZLIB_VERSION"

cat > "$work/cross.ini" <<EOF
[binaries]
c='aarch64-linux-gnu-gcc'
cpp='aarch64-linux-gnu-g++'
ar='aarch64-linux-gnu-ar'
strip='aarch64-linux-gnu-strip'
pkg-config='pkg-config'
[properties]
sys_root='$work/sys'
pkg_config_libdir='$work/sys/usr/lib/aarch64-linux-gnu/pkgconfig'
needs_exe_wrapper=true
[host_machine]
system='linux'
cpu_family='aarch64'
cpu='aarch64'
endian='little'
[built-in options]
cpp_args=['-I$work/sys/usr/include/aarch64-linux-gnu','-I$work/sys/usr/include','-march=armv8.2-a+rcpc']
cpp_link_args=['-Wl,--allow-shlib-undefined']
EOF

git -C "$work/dxvk" apply --check "$work/engine/android/patches/dxvk-unified-memory.patch"
git -C "$work/dxvk" apply "$work/engine/android/patches/dxvk-unified-memory.patch"
export PKG_CONFIG_PATH="$work/sys/usr/lib/aarch64-linux-gnu/pkgconfig"
meson setup "$work/gfx" "$work/dxvk" --cross-file "$work/cross.ini" --buildtype plain -Doptimization=1 -Ddebug=false -Denable_d3d9=true -Denable_d3d8=false -Denable_d3d10=false -Denable_d3d11=false -Denable_dxgi=false -Ddxvk_native_wsi=sdl2
ninja -C "$work/gfx" -j4

cp -a "$work/engine" "$work/engine-build"
base=$work
inc=$work/sys/usr/include
lib=$work/sys/usr/lib/aarch64-linux-gnu
cd "$work/engine-build/src/native"
cc="$clang --target=aarch64-linux-gnu --sysroot=/usr/aarch64-linux-gnu -march=armv8.2-a+rcpc -mtune=cortex-a76"
make -j5 CC="$cc" RECOMP_EXTRA=-DRECOMP_TSO RECOMP_OPT=-O1 \
  DXVK="$work/dxvk" DXVK_LIB="$work/gfx/src/d3d9" FAUDIO_LIB="$lib" \
  DEP_INCLUDES="-I$inc/aarch64-linux-gnu -I$inc -I$inc/SDL2" \
  FFMPEG_LIBS="-Wl,--allow-shlib-undefined -lavformat -lavcodec -lswresample -lavutil -lz -lm" \
  $(for source in ../../build/recomp/native/*.c; do printf '%s ' "../../build/native/gen/$(basename "$source" .c).o"; done)
generated_count=$(find ../../build/recomp/native -maxdepth 1 -name '*.c' | wc -l)
object_count=$(find ../../build/native/gen -maxdepth 1 -name '*.o' | wc -l)
[[ $generated_count == "$object_count" ]] || die "generated recomp object count mismatch: $object_count/$generated_count"
cat > "$work/window.cpp" <<'CPP'
#include <SDL2/SDL.h>
namespace native {
extern SDL_Window *g_sdl_window;
bool WaitForWindow(int seconds) {
    for (int n = 0; n <= seconds * 10; ++n) {
        if (g_sdl_window && (SDL_GetWindowFlags(g_sdl_window) & SDL_WINDOW_SHOWN)) return true;
        if (n < seconds * 10) SDL_Delay(100);
    }
    return false;
}
}
CPP
aarch64-linux-gnu-g++ -O2 -I"$inc" -I"$inc/aarch64-linux-gnu" -I"$inc/SDL2" -c "$work/window.cpp" -o "$work/window.o"
make -j3 CC=aarch64-linux-gnu-gcc CXX=aarch64-linux-gnu-g++ RECOMP_EXTRA=-DRECOMP_TSO \
  DXVK="$work/dxvk" DXVK_LIB="$work/gfx/src/d3d9" FAUDIO_LIB="$lib" \
  DEP_INCLUDES="-I$inc/aarch64-linux-gnu -I$inc -I$inc/SDL2" \
  LDFLAGS="-rdynamic -pthread -L$work/gfx/src/d3d9 -L$lib -Wl,--allow-shlib-undefined -ldxvk_d3d9 -lFAudio $work/window.o -lSDL2 -lavformat -lavcodec -lswresample -lavutil -lz -lm -ldl" \
  >"$work/host-build.log" 2>&1 || { tail -40 "$work/host-build.log" >&2; die "native host build failed"; }
cp "$work/engine-build/build/native/proto-native" "$work/pack/proto-native"
cp -L "$work/gfx/src/d3d9/libdxvk_d3d9.so.0" "$lib/libFAudio.so.0" "$lib/libstb.so.0" "$work/pack/lib/"
aarch64-linux-gnu-strip "$work/pack/proto-native"
readelf -h "$work/pack/proto-native" | grep -q 'AArch64'
mkdir -p "$output_dir/lib"
install -m 0755 "$work/pack/proto-native" "$output_dir/proto-native"
install -m 0644 "$work/pack/lib/libdxvk_d3d9.so.0" "$output_dir/lib/"
install -m 0644 "$work/pack/lib/libFAudio.so.0" "$output_dir/lib/"
install -m 0644 "$work/pack/lib/libstb.so.0" "$output_dir/lib/"
cat > "$output_dir/build-info.txt" <<EOF
ProtoDroid commit: $PROTODROID_COMMIT
DXVK commit: $DXVK_COMMIT
Prototype build DLL SHA-256: $ENGINE_DLL_SHA256
Architecture: Linux AArch64, armv8.2-a+rcpc
EOF
printf 'Runtime built at %s\n' "$output_dir"
