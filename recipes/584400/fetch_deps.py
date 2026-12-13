#!/usr/bin/env python3
"""Fetch checksum-verified, pinned ARM64 Ogg/Theora development packages."""
import concurrent.futures
import hashlib
import lzma
import pathlib
import subprocess
import sys
import urllib.request

root = pathlib.Path(sys.argv[1])
indexes = {}
for pocket in ("main", "universe"):
    url = f"https://ports.ubuntu.com/ubuntu-ports/dists/resolute/{pocket}/binary-arm64/Packages.xz"
    path = root / f"{pocket}.xz"
    urllib.request.urlretrieve(url, path)
    indexes[pocket] = path

pins = {
    "libogg-dev": "1.3.6-2",
    "libogg0": "1.3.6-2",
    "libtheora-dev": "1.2.0+dfsg-6",
    "libtheora1": "1.2.0+dfsg-6",
    "libtheoradec2": "1.2.0+dfsg-6",
    "libtheoraenc2": "1.2.0+dfsg-6",
}
records = {}
for index in indexes.values():
    for paragraph in lzma.open(index, "rt").read().split("\n\n"):
        fields = dict(line.split(": ", 1) for line in paragraph.splitlines() if ": " in line)
        name = fields.get("Package")
        if name in pins and fields.get("Version") == pins[name]:
            records[name] = fields
if set(records) != set(pins):
    raise SystemExit("Pinned Ubuntu package missing from signed distribution index")

def fetch(item):
    name, fields = item
    path = root / (name + ".deb")
    url = "https://ports.ubuntu.com/ubuntu-ports/" + fields["Filename"]
    urllib.request.urlretrieve(url, path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != fields["SHA256"]:
        raise SystemExit("Package checksum mismatch: " + name)
    subprocess.run(["dpkg-deb", "-x", path, root / "deps"], check=True)

with concurrent.futures.ThreadPoolExecutor(4) as pool:
    list(pool.map(fetch, records.items()))
