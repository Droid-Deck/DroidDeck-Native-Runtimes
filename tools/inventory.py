"""Generate a browsing report from a DroidDeck export and GitHub observations."""
from collections import Counter
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ARM = re.compile("arm64|aarch64", re.I)
LINUX = re.compile("linux|raspberry.pi|appimage|[.]deb$", re.I)
EXCLUDE = re.compile("android|darwin|freebsd|macos|symbols|[.]app[.]|[.]apk$", re.I)
FORMATS = (".tar.gz", ".tar.xz", ".tgz", ".zip", ".deb", ".appimage", ".tar.zst")
BUILD = {"cmakelists.txt", "makefile", "cargo.toml", "meson.build", "configure", "configure.ac",
         "sconstruct", "build.zig", "premake5.lua", "linux", "linux-arm64"}


def linux_name(name):
    return bool(ARM.search(name) and LINUX.search(name) and not EXCLUDE.search(name)
                and name.lower().endswith(FORMATS))


def classify(row):
    if any(f["linux_assets"] for f in row["forks"]):
        return "linux_arm64_asset"
    if any(f["build_hints"] for f in row["forks"]):
        return "build_hint"
    if any(not f["tree"] or not f["release_checked"] for f in row["forks"]):
        return "incomplete"
    return "no_signal"


def generate(export, trees, releases, checks):
    rows = []
    for port in sorted(export["entries"], key=lambda p: p["id"]):
        row = {k: port[k] for k in ("id", "game", "feeds", "origin")}
        row["forks"] = []
        for fork in port["forks"]:
            repo, tag = fork["repo"], fork["tag"]
            tree = trees[repo, tag]
            assets = releases[repo, tag]["assets"]
            linux = []
            for a in assets or []:
                if linux_name(a["name"]):
                    asset = dict(a)
                    proof = checks.get(a["digest"])
                    if proof and a["digest"]:
                        asset["inspection"] = proof
                    linux.append(asset)
            row["forks"].append(dict(repo=repo, tag=tag, tree=tree["tree"], tree_ref=tree["ref"],
                release_checked=assets is not None, linux_assets=linux,
                build_hints=sorted(n for n in tree["names"] if n.lower() in BUILD)))
        row["signal"] = classify(row)
        rows.append(row)
    return dict(schema_version=1, recompa=export["recompa"], buddy=export["buddy"], entries=rows)


def render(data, catalog):
    rows = data["entries"]
    mapped = {g["catalog_id"]:g for g in catalog["games"]}
    related = {other: s for g in catalog["games"] for s in g["steam"]
               for other in s.get("related_listings", [])}
    ids = [row["id"] for row in rows]
    if len(ids) != len(set(ids)) or set(mapped) - set(ids):
        raise ValueError("Duplicate or missing catalog ID")
    totals = Counter(row["signal"] for row in rows)
    forks = [f for row in rows for f in row["forks"]]
    out = ["# DroidDeck Recomps coverage", "",
        f"Android feed snapshot · {catalog['catalog_source']['checked_at']} · "
        f"{data['recompa']} Recompa + {data['buddy']} Decomp Buddy before merging.",
        f"**{len(rows)} entries** across {len(set(f['repo'].lower() for f in forks))} repositories. "
        "A game can have multiple ports. Each row represents one entry in the app.", "",
        f"- {totals['linux_arm64_asset']} have a release filename suggesting Linux ARM64.",
        f"- {totals['build_hint']} more have a top-level build file or Linux directory.",
        f"- {totals['no_signal']} have neither signal in the checked release and repository root.",
        f"- Incomplete with no positive signal and at least one unavailable lookup: {totals['incomplete']}.", "",
        "These are discovery signals. A build file can target Android only. An ARM64 ELF can be "
        "a launcher or require extra data. Missing signals leave nested builds and other versions open. "
        "See [raw observations](inventory.json) for tags, tree IDs, filenames and checksums. "
        "Steam mappings are reviewed separately. See [device results](validation.md) for gameplay and input limits.", "",
        "| Android listing | Steam mapping | Linux ARM64 evidence |", "|---|---|---|"]
    for row in sorted(rows, key=lambda r:(r["id"] not in mapped,
                                            r["signal"] != "linux_arm64_asset", r["game"].lower())):
        if row["signal"] != classify(row):
            raise ValueError(row["id"])
        game = mapped.get(row["id"])
        apps = game["steam"] if game else [related[row["id"]]] if row["id"] in related else []
        steam = ", ".join(f"[{s['appid']}]({s['store_url']})" for s in apps) or "—"
        status = {"build_hint":"Build hint", "incomplete":"Incomplete", "no_signal":"No signal",
                  "linux_arm64_asset":"Filename"}[row["signal"]]
        checks = [a["inspection"] for f in row["forks"] for a in f["linux_assets"] if a.get("inspection")]
        if checks:
            status = ("AppImage launcher only" if all(c == ["AppImage runtime only"] for c in checks)
                      else "ARM64 ELF observed")
        if game and game["build"]:
            status = f"[{game['status']}](../{game['build']['recipe']})"
            status += " · " + game["verification"].replace("_", " ")
        title = row["game"].replace("|","&#124;").replace("[","&#91;").replace("]","&#93;").replace("<","&lt;").replace("\n"," ")
        repo = (game["source"]["repository"] if game else
                next((f["repo"] for f in row["forks"] if f["linux_assets"]), row["forks"][0]["repo"]))
        out.append(f"| [{title}](https://github.com/{repo}) | {steam} | {status} |")
    return "\n".join(out)+"\n"


if __name__ == "__main__":
    path = ROOT / "catalog/inventory.json"
    if len(sys.argv) == 2:
        workspace = Path(sys.argv[1])
        def read(name):
            return {(d["repo"], d["tag"]):d for p in (workspace / name).glob("*.json")
                    for d in [json.loads(p.read_text(encoding="utf-8"))]}
        data = generate(json.loads((workspace / "export.json").read_text(encoding="utf-8")),
                        read("trees"), read("releases"), json.loads((workspace/"checks.json").read_text()))
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    report = render(json.loads(path.read_text(encoding="utf-8")),
                    json.loads((path.parent/"catalog.json").read_text(encoding="utf-8")))
    (path.parent/"coverage.md").write_text(report, encoding="utf-8")
