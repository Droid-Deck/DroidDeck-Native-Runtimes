#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "usage: $0 OUTPUT_DIR" >&2
    exit 2
fi

output=$(mkdir -p "$1" && cd "$1" && pwd)
script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

julius_repo=https://github.com/bvschaik/julius.git
julius_commit=127b5ddb4a80d6fc6b11b19fe8d8c22db2459c78
mixer_repo=https://github.com/libsdl-org/SDL_mixer.git
mixer_commit=6103316427a8479e5027e41ab9948bebfc1c3c19
build_type=${BUILD_TYPE:-Release}

git clone --filter=blob:none "$julius_repo" "$work/julius"
git -C "$work/julius" checkout --detach "$julius_commit"
test "$(git -C "$work/julius" rev-parse HEAD)" = "$julius_commit"

git clone --filter=blob:none "$mixer_repo" "$work/SDL_mixer"
git -C "$work/SDL_mixer" checkout --detach "$mixer_commit"
test "$(git -C "$work/SDL_mixer" rev-parse HEAD)" = "$mixer_commit"

cmake_args=(
    -DCMAKE_BUILD_TYPE="$build_type"
)
if [[ -n ${CMAKE_TOOLCHAIN_FILE:-} ]]; then
    cmake_args+=("-DCMAKE_TOOLCHAIN_FILE=$CMAKE_TOOLCHAIN_FILE")
fi
if [[ -n ${CMAKE_PREFIX_PATH:-} ]]; then
    cmake_args+=("-DCMAKE_PREFIX_PATH=$CMAKE_PREFIX_PATH")
fi
if [[ -n ${CMAKE_SYSROOT:-} ]]; then
    cmake_args+=("-DCMAKE_SYSROOT=$CMAKE_SYSROOT")
fi

cmake -S "$work/SDL_mixer" -B "$work/mixer-build" "${cmake_args[@]}" \
    -DBUILD_SHARED_LIBS=OFF \
    -DSDL2MIXER_BUILD_SHARED_LIBS=OFF \
    -DSDL2MIXER_VENDORED=ON \
    -DSDL2MIXER_SAMPLES=OFF \
    -DSDL2MIXER_CMD=OFF \
    -DSDL2MIXER_FLAC=ON \
    -DSDL2MIXER_FLAC_LIBFLAC=OFF \
    -DSDL2MIXER_FLAC_DRFLAC=ON \
    -DSDL2MIXER_MP3=ON \
    -DSDL2MIXER_MP3_DRMP3=ON \
    -DSDL2MIXER_MIDI=OFF \
    -DSDL2MIXER_MOD=OFF \
    -DSDL2MIXER_OPUS=OFF \
    -DSDL2MIXER_VORBIS=STB \
    -DSDL2MIXER_WAVE=ON \
    -DCMAKE_INSTALL_PREFIX="$work/mixer-stage"
cmake --build "$work/mixer-build" --parallel "${BUILD_JOBS:-2}"
cmake --install "$work/mixer-build"

julius_args=(
    -DCMAKE_BUILD_TYPE="$build_type"
    -DSDL2MIXER_INCLUDE_DIR="$work/mixer-stage/include/SDL2"
    -DSDL2_MIXER_INCLUDE_DIR="$work/mixer-stage/include/SDL2"
    -DSDL2_MIXER_LIBRARY="$work/mixer-stage/lib/libSDL2_mixer.a"
)
if [[ -n ${CMAKE_TOOLCHAIN_FILE:-} ]]; then
    julius_args+=("-DCMAKE_TOOLCHAIN_FILE=$CMAKE_TOOLCHAIN_FILE")
fi
if [[ -n ${CMAKE_PREFIX_PATH:-} ]]; then
    julius_args+=("-DCMAKE_PREFIX_PATH=$CMAKE_PREFIX_PATH")
fi
if [[ -n ${SDL2_INCLUDE_DIR:-} ]]; then
    julius_args+=("-DSDL2_INCLUDE_DIR=$SDL2_INCLUDE_DIR")
fi
if [[ -n ${SDL2_LIBRARY:-} ]]; then
    julius_args+=("-DSDL2_LIBRARY=$SDL2_LIBRARY")
fi
if [[ -n ${CMAKE_SYSROOT:-} ]]; then
    julius_args+=("-DCMAKE_SYSROOT=$CMAKE_SYSROOT")
fi
if [[ -n ${CMAKE_EXE_LINKER_FLAGS:-} ]]; then
    julius_args+=("-DCMAKE_EXE_LINKER_FLAGS=$CMAKE_EXE_LINKER_FLAGS")
fi

cmake -S "$work/julius" -B "$work/julius-build" "${julius_args[@]}"
cmake --build "$work/julius-build" --parallel "${BUILD_JOBS:-2}"

mkdir -p "$output/licenses"
install -m 0755 "$work/julius-build/julius" "$output/julius"
install -m 0644 "$work/julius/LICENSE.txt" "$output/licenses/Julius-LICENSE.txt"
install -m 0644 "$work/SDL_mixer/LICENSE.txt" "$output/licenses/SDL2_mixer-LICENSE.txt"
cat >"$output/provenance.json" <<EOF
{
  "name": "Julius",
  "source": {
    "repository": "$julius_repo",
    "commit": "$julius_commit"
  },
  "audio": {
    "repository": "$mixer_repo",
    "commit": "$mixer_commit",
    "linkage": "static",
    "formats": ["WAV", "MP3", "FLAC", "OGG Vorbis"]
  },
  "executable": "julius",
  "runtime_dependencies": ["libSDL2-2.0.so.0", "Linux system libraries"],
  "usage": "julius [OPTIONS] DATA_DIR",
  "game_data_required": true,
  "user_game_files_included": false,
  "distribution_review": "Julius is AGPL-3.0-or-later. Provide complete corresponding source for any distributed binary."
}
EOF
