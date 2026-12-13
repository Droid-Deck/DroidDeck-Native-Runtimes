#!/usr/bin/env bash
set -euo pipefail

# Build Crispy Doom for the current Linux host. No game data is downloaded or
# bundled. Cross builds may set TOOLCHAIN_FILE and optionally SYSROOT.
if [[ $# -ne 1 ]]; then
  echo "usage: $0 OUTPUT_DIR" >&2
  exit 2
fi
OUTPUT_DIR=$1
REPO=https://github.com/fabiangreffrath/crispy-doom.git
COMMIT=fdeabe4c23a833534b70aa84a22f1685aae7125d
WORK_DIR=$(mktemp -d "${TMPDIR:-/tmp}/droiddeck-crispy-doom.XXXXXXXX")
trap 'rm -rf "$WORK_DIR"' EXIT

mkdir -p "$OUTPUT_DIR"
git init -q "$WORK_DIR/source"
git -C "$WORK_DIR/source" remote add origin "$REPO"
git -C "$WORK_DIR/source" fetch --depth 1 origin "$COMMIT"
git -C "$WORK_DIR/source" checkout --detach -q FETCH_HEAD
actual=$(git -C "$WORK_DIR/source" rev-parse HEAD)
test "$actual" = "$COMMIT"

cmake_args=(
  -S "$WORK_DIR/source"
  -B "$WORK_DIR/build"
  -DCMAKE_BUILD_TYPE=Release
  -DCMAKE_INSTALL_PREFIX=/usr
  -DCMAKE_C_STANDARD_LIBRARIES=-lm
  -DENABLE_SDL2_MIXER=OFF
  -DENABLE_SDL2_NET=OFF
)
if [[ -n "${TOOLCHAIN_FILE:-}" ]]; then
  cmake_args+=("-DCMAKE_TOOLCHAIN_FILE=$TOOLCHAIN_FILE" "-DCMAKE_C_FLAGS=-Wl,--allow-shlib-undefined")
fi
if [[ -n "${SYSROOT:-}" ]]; then
  cmake_args+=("-DCMAKE_SYSROOT=$SYSROOT" "-DCMAKE_FIND_ROOT_PATH=$SYSROOT")
fi
cmake "${cmake_args[@]}"
cmake --build "$WORK_DIR/build" --target crispy-doom --parallel "${BUILD_JOBS:-2}"

install -m 0755 "$WORK_DIR/build/src/crispy-doom" "$OUTPUT_DIR/crispy-doom"
install -m 0644 "$WORK_DIR/source/COPYING.md" "$OUTPUT_DIR/COPYING.md"
printf '%s\n' "$COMMIT" > "$OUTPUT_DIR/UPSTREAM_COMMIT"