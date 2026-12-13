"""Render the Android ARM64 review independently from Steam's launch index."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

if __package__:
    from .android import plan
else:
    from android import plan

CAT = Path(__file__).resolve().parents[1] / "catalog"


def read(name):
    return json.loads((CAT / (name + ".json")).read_text(encoding="utf8"))


def validate(inventory, rows):
    expected = Counter((e["id"], f["repo"], f["tag"]) for e in inventory
                       for f in e["forks"])
    if Counter((r["id"], r["repo"], r["release"]) for r in rows) != expected:
        raise ValueError("Android release coverage changed")
    for r in rows:
        if not r["url"].startswith("https://github.com/" + r["repo"] + "/releases/download/"):
            raise ValueError("wrong repository")
        if r.get("error") == "HTTP 404" and "libraries" not in r:
            continue
        if r["checksum_source"] not in ("github", "local") or r["bytes"] <= 0:
            raise ValueError("missing archive evidence")
        for key in ["sha256"] + (["member_sha256"] if "member" in r else []):
            if not re.fullmatch("[0-9a-f]{64}", r[key]):
                raise ValueError("invalid archive digest")
        for name, lib in r["libraries"].items():
            if (not re.fullmatch(r"[\w.+-]+\.so", name) or lib["size"] <= 0
                    or not re.fullmatch("[0-9a-f]{64}", lib["sha256"])):
                raise ValueError("invalid library")
        if not set(r.get("sdl_checked", [])).issubset(r["libraries"]):
            raise ValueError("unknown SDL target")


def route(r):
    if r.get("error"):
        return "Unavailable", r["error"]
    libs = r["libraries"]
    if not libs:
        return "No ARM64 library", ", ".join(r["abis"]) or "Inspect assets and Java code"
    selected = plan(r)
    if selected:
        return "Local SDL2 package", selected[0]
    for name, lib in libs.items():
        if "LinkGameLogicDLL" in lib.get("entry", []):
            return "RSDK game logic", name
    for marker, engine in (("libunity.so", "Unity"), ("libgodot_android.so", "Godot"),
                           ("libmonosgen-2.0.so", "Mono"), ("libgdx.so", "libGDX")):
        if marker in libs:
            return "Engine host", engine
    targets = [(n, l) for n, l in libs.items() if "SDL_main" in l.get("entry", [])]
    for n, lib in targets:
        for version in ("SDL3", "SDL2"):
            if "lib" + version + ".so" in lib["needed"]:
                reasons = []
                if lib.get("jni"):
                    reasons.append("JNI exports")
                if lib["size"] < 65536:
                    reasons.append("small entry stub")
                reasons.extend(lib.get("missing_sdl", [])[:2])
                reasons.extend(lib.get("android_calls", [])[:2])
                if r["checksum_source"] == "local":
                    reasons.append("local pin")
                return version + " review", n + " · " + (", ".join(reasons) or "check host and dependencies")
    if targets:
        return "Custom SDL", targets[0][0]
    for n, lib in libs.items():
        if set(lib.get("entry", [])) & {"ANativeActivity_onCreate", "GameActivity_onCreate", "android_main"}:
            return "Activity host", n
    if any(l.get("jni") or "JNI_OnLoad" in l.get("entry", []) for l in libs.values()):
        return "JNI review", "Trace Java entry and state"
    return "Custom host", "Inspect native entry and assets"


def generate():
    inventory = read("inventory")["entries"]
    rows = read("android-releases")
    validate(inventory, rows)
    games = read("catalog")["games"]
    apps = {g["catalog_id"]: [a["appid"] for a in g["steam"]] for g in games}
    ids = {e["id"] for e in inventory}
    for game in games:
        for app in game["steam"]:
            for other in app.get("related_listings", []):
                if other not in ids or other in apps:
                    raise ValueError(f"Invalid secondary Steam match: {other}")
                apps[other] = [app["appid"]]
    tests = read("android-tests")
    ports = defaultdict(list)
    counts = Counter()
    for r in rows:
        kind, detail = route(r)
        counts[kind] += 1
        sha = r.get("sha256")
        observation = tests.pop(sha, None)
        ports[r["id"]].append(dict(repo=r["repo"], tag=r["release"], sha256=sha,
                                   route=kind, detail=detail, thor=observation))
    if tests:
        raise ValueError("orphan device results")
    entries = [dict(id=e["id"], game=e["game"], steam=apps.get(e["id"], []),
                    ports=ports[e["id"]]) for e in inventory]
    report = ["# Android ARM64 ports", "",
              f"{len(entries)} listings · {len(rows)} ports · {sum(bool(r.get('libraries')) for r in rows)} with ARM64 libraries",
              "", "One row per port. Steam IDs identify the game only. Local packages are experimental. "
              "Thor observations are direct Bionic probes without retail data unless marked Steam. "
              "A blank result means untested. [Build instructions](../README.md) · [Archive pins and ELF evidence](android-releases.json)",
              "", " | ".join(f"{n} {k}" for k, n in counts.most_common()), "",
              "Game | Steam | Android port | Route | Entry or next check | Thor",
              "---|---|---|---|---|---"]
    for e in sorted(entries, key=lambda x: x["game"].casefold()):
        steam = ", ".join(f"[{a}](https://store.steampowered.com/app/{a}/)" for a in e["steam"])
        for p in e["ports"]:
            repo = p["repo"]
            report.append(" | ".join([e["game"].replace("|", r"\|"), steam,
                          f"[{repo}](https://github.com/{repo})", p["route"], p["detail"], p["thor"] or "—"]))
    template = Path(__file__).with_name("android.html").read_text(encoding="utf8")
    embedded = json.dumps(entries, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return {"android.html": template.replace("__CATALOG__", embedded),
            "android-index.json": json.dumps(entries, indent=2, ensure_ascii=False) + "\n",
            "android.md": "\n".join(report) + "\n"}


if __name__ == "__main__":
    for name, text in generate().items():
        (CAT / name).write_text(text, encoding="utf8", newline="\n")
