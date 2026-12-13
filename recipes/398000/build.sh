#!/usr/bin/env bash
set -euo pipefail
[[ $# == 1 ]] || { echo "usage: $0 OUTPUT_DIR" >&2; exit 2; }
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
url=https://github.com/LBALab/lba2-classic-community/releases/download/v0.13.2/lba2cc-0.13.2-linux-aarch64.tar.gz
curl --fail --silent --show-error --location --proto '=https' --max-filesize 50000000 "$url" -o "$work/runtime.tar.gz"
echo "2035640c8d77ff635199c054855d065442574c1a0eac7e40cf596905a351c2e1  $work/runtime.tar.gz" | sha256sum -c -
tar -xOzf "$work/runtime.tar.gz" lba2cc-0.13.2-linux-aarch64/lba2cc > "$work/lba2cc"
install -Dm755 "$work/lba2cc" "$1/lba2cc"
