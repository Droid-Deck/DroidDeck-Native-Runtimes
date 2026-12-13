#!/usr/bin/env bash
set -euo pipefail

# Sonic Mania's game logic is source-built into the RSDKv5U executable. The
# upstream source tree pins the matching RSDK engine as a git submodule.
readonly MANIA_COMMIT=a6daef9262660291bcb52571c52eb57bf19ee60c
readonly ENGINE_COMMIT=bd5939658fa9987bd2d4384799cacd57aa432eec
readonly MANIA_URL=https://github.com/RSDKModding/Sonic-Mania-Decompilation.git

[[ $# == 1 ]] || { echo "usage: $0 OUTPUT_DIR" >&2; exit 2; }
output=$(mkdir -p "$1" && cd "$1" && pwd)
sysroot=${AARCH64_SYSROOT:-}
[[ -n $sysroot && -d $sysroot/usr/include/SDL2 && -f $sysroot/usr/lib/aarch64-linux-gnu/libSDL2.so ]] || {
  echo "Set AARCH64_SYSROOT to an ARM64 Linux sysroot with SDL2 development files" >&2
  exit 1
}
for tool in git cmake pkg-config aarch64-linux-gnu-gcc aarch64-linux-gnu-g++; do
  command -v "$tool" >/dev/null || { echo "Missing build tool: $tool" >&2; exit 1; }
done

work=$(mktemp -d "${TMPDIR:-/tmp}/ddnative-sonic.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
if [[ -n ${MANIA_SOURCE_DIR:-} ]]; then
  source=$(realpath -e "$MANIA_SOURCE_DIR")
else
  git init -q "$work/source"
  git -C "$work/source" remote add origin "$MANIA_URL"
  git -C "$work/source" fetch --depth 1 origin "$MANIA_COMMIT"
  git -C "$work/source" checkout -q --detach FETCH_HEAD
  source="$work/source"
fi
[[ $(git -C "$source" rev-parse HEAD) == "$MANIA_COMMIT" ]] || {
  echo "Sonic Mania source revision does not match the recipe pin" >&2
  exit 1
}
git -C "$source" submodule update --init --recursive --depth 1
[[ $(git -C "$source/dependencies/RSDKv5" rev-parse HEAD) == "$ENGINE_COMMIT" ]] || {
  echo "RSDK engine submodule does not match the catalog pin" >&2
  exit 1
}

python3 "$(dirname "$0")/fetch_deps.py" "$work"
mkdir -p "$work/pkgconfig" "$work/deps/usr/include" "$work/deps/usr/include/aarch64-linux-gnu" "$work/deps/usr/lib/aarch64-linux-gnu"
ln -s "$sysroot/usr/include/SDL2" "$work/deps/usr/include/SDL2"
ln -s "$sysroot/usr/include/aarch64-linux-gnu/SDL2" "$work/deps/usr/include/aarch64-linux-gnu/SDL2"
ln -s "$sysroot/usr/lib/aarch64-linux-gnu/libSDL2.so" "$work/deps/usr/lib/aarch64-linux-gnu/libSDL2.so"
cat >"$work/pkgconfig/sdl2.pc" <<'EOF'
prefix=/usr
libdir=${prefix}/lib/aarch64-linux-gnu
includedir=${prefix}/include
Name: sdl2
Description: SDL2 from the supplied target sysroot
Version: 2.32.10
Libs: -L${libdir} -lSDL2
Libs.private:
Cflags: -I${includedir} -I${includedir}/SDL2 -I${includedir}/aarch64-linux-gnu -D_REENTRANT
EOF
export PKG_CONFIG_SYSROOT_DIR="$work/deps"
export PKG_CONFIG_LIBDIR="$work/pkgconfig:$work/deps/usr/lib/aarch64-linux-gnu/pkgconfig"
toolchain="$work/aarch64-linux.cmake"
cat >"$toolchain" <<EOF
set(CMAKE_SYSTEM_NAME Linux)
set(CMAKE_SYSTEM_PROCESSOR aarch64)
set(CMAKE_C_COMPILER aarch64-linux-gnu-gcc)
set(CMAKE_CXX_COMPILER aarch64-linux-gnu-g++)
set(CMAKE_FIND_ROOT_PATH "$work/deps;$sysroot;/usr/aarch64-linux-gnu")
set(CMAKE_FIND_ROOT_PATH_MODE_PROGRAM NEVER)
set(CMAKE_FIND_ROOT_PATH_MODE_LIBRARY ONLY)
set(CMAKE_FIND_ROOT_PATH_MODE_INCLUDE ONLY)
set(CMAKE_FIND_ROOT_PATH_MODE_PACKAGE ONLY)
EOF
cmake -S "$source" -B "$work/build" -DCMAKE_TOOLCHAIN_FILE="$toolchain" \
  -DWITH_RSDK=ON -DGAME_STATIC=ON -DGAME_INCLUDE_EDITOR=OFF \
  -DGAME_VERSION=6 -DRETRO_REVISION=3 -DRETRO_SUBSYSTEM=SDL2 \
  -DRETRO_DISABLE_PLUS=ON -DRETRO_MOD_LOADER=OFF -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_EXE_LINKER_FLAGS="-Wl,--allow-shlib-undefined -L$work/deps/usr/lib/aarch64-linux-gnu -L$sysroot/usr/lib/aarch64-linux-gnu -Wl,-rpath-link,$work/deps/usr/lib/aarch64-linux-gnu -Wl,-rpath-link,$sysroot/usr/lib/aarch64-linux-gnu"
cmake --build "$work/build" --target RetroEngine --parallel "${BUILD_JOBS:-3}"
install -m 0755 "$work/build/dependencies/RSDKv5/RSDKv5U" "$output/sonic-mania-native"
install -m 0644 "$source/LICENSE.md" "$output/SONIC_MANIA_LICENSE.md"
install -m 0644 "$source/dependencies/RSDKv5/LICENSE.md" "$output/RSDKV5_LICENSE.md"
mkdir -p "$output/lib"
for library in libogg.so.0 libtheora.so.1 libtheoradec.so.2 libtheoraenc.so.2; do
  install -m 0644 "$work/deps/usr/lib/aarch64-linux-gnu/$library" "$output/lib/$library"
done
cat >"$output/build-info.json" <<EOF
{
  "game_source": "$MANIA_URL",
  "game_commit": "$MANIA_COMMIT",
  "engine_source": "https://github.com/RSDKModding/RSDKv5-Decompilation.git",
  "engine_commit": "$ENGINE_COMMIT",
  "executable": "sonic-mania-native",
  "architecture": "aarch64-linux-gnu",
  "game_logic_included": true,
  "game_data_required": true,
  "game_data_included": false,
  "runtime_dependencies": ["libSDL2-2.0.so.0", "libogg.so.0", "libtheora.so.1", "libtheoradec.so.2", "libtheoraenc.so.2", "Linux system libraries"]
}
EOF
