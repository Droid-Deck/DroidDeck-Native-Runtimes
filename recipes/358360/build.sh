#!/usr/bin/env bash
set -euo pipefail
[[ $# == 1 ]] || { echo "usage: $0 OUTPUT_DIR" >&2; exit 2; }
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
commit=746c35a256bfa2afc6732c7923be9e2e777d6bf0
git clone --quiet --depth 1 --branch v0.8.2 https://github.com/skynettx/raptor.git "$work/src"
test "$(git -C "$work/src" rev-parse HEAD)" = "$commit"
cmake -S "$work/src" -B "$work/build" -DCMAKE_BUILD_TYPE=Release
cmake --build "$work/build" --parallel "${BUILD_JOBS:-2}" --target raptor
install -Dm755 "$work/build/bin/raptor" "$1/raptor"
