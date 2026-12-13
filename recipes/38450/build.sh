#!/usr/bin/env bash
set -euo pipefail
[[ $# == 1 ]] || { echo "usage: $0 OUTPUT_DIR" >&2; exit 2; }
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
url=https://github.com/nautilusbits/mdk-sdl/releases/download/v2.0.0/mdk-linux-arm64.tar.gz
curl --fail --silent --show-error --location --proto '=https' --max-filesize 4000000 "$url" -o "$work/mdk.tar.gz"
echo "12033aeef1f3106fd97fb818c9f337c2189fa3e3320df344eedfabcf3500fb12  $work/mdk.tar.gz" | sha256sum -c -
tar -xOzf "$work/mdk.tar.gz" mdk-sdl > "$work/mdk-sdl"
install -Dm755 "$work/mdk-sdl" "$1/mdk-sdl"
