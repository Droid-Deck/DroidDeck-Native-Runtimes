"""Cache GitHub metadata for the Android listings. Never run or download release assets."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote


def query(endpoint):
    result = subprocess.run(["gh", "api", endpoint], capture_output=True, timeout=60)
    if result.returncode:
        if b"HTTP 404" in result.stderr or b"HTTP 409" in result.stderr:
            return None
        raise RuntimeError(result.stderr.decode(errors="replace")[:200])
    return json.loads(result.stdout)


def scan(workspace, repo, tag):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo) or ".." in repo:
        raise ValueError("unexpected repository name")
    filename = sha256(f"{repo}@{tag}".encode()).hexdigest() + ".json"
    root = "repos/" + repo
    tree = workspace / "trees" / filename
    if not tree.exists():
        info = None
        for ref in dict.fromkeys([tag or "HEAD", "HEAD"]):
            info = query(root + "/git/trees/" + quote(ref, safe=""))
            if info:
                break
        tree.write_text(json.dumps(dict(repo=repo, tag=tag, ref=ref if info else None,
            tree=info["sha"] if info else None,
            names=[f["path"] for f in info["tree"]] if info else [])))
    release = workspace / "releases" / filename
    if not release.exists():
        info = query(root + "/releases/" + ("tags/" + quote(tag, safe="") if tag else "latest"))
        assets = [{k: a.get(k) for k in ("name", "digest", "size")}
                  for a in info["assets"]] if info else None
        release.write_text(json.dumps(dict(repo=repo, tag=tag, assets=assets)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    work = parser.parse_args().workspace
    data = json.loads((work / "export.json").read_text(encoding="utf8"))
    for directory in ("trees", "releases"):
        (work / directory).mkdir(exist_ok=True)
    if not (work / "checks.json").exists():
        (work / "checks.json").write_text("{}")
    pairs = sorted({(f["repo"], f["tag"]) for p in data["entries"] for f in p["forks"]})
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda pair: scan(work, *pair), pairs))
