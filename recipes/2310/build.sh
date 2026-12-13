#!/usr/bin/env bash
set -euo pipefail
[[ $# == 1 ]] || { echo "usage: $0 OUTPUT_DIR" >&2; exit 2; }
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
url=https://github.com/marcinkoza0922/quake-source-port/releases/download/v0.2.3/quake-source-port-v0.2.3-linux-arm64.tar.gz
curl --fail --silent --show-error --location --proto '=https' --max-filesize 50000000 "$url" -o "$work/runtime.tar.gz"
echo "790986861e1e10df05112986cbcf7beab6d2c43f32527598f3530423ab53634e  $work/runtime.tar.gz" | sha256sum -c -
tar -xOzf "$work/runtime.tar.gz" quake-source-port-v0.2.3-linux-arm64/quake-source-port > "$work/quake-source-port"
install -Dm755 "$work/quake-source-port" "$1/quake-source-port"
