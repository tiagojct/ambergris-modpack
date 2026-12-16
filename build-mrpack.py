#!/usr/bin/env python3
"""Build a Modrinth modpack (.mrpack) for Minecraft 1.21.1 NeoForge.

Reads mod slugs from mods-modrinth.txt, picks the newest release build for
NeoForge 1.21.1 (beta if no release exists), adds required dependencies, and
writes dist/<name>-<version>.mrpack plus dist/resolved.txt. Files in the
project's overrides/ folder are packed under overrides/ in the .mrpack.

Usage: python3 build-mrpack.py [pack-version]
"""
import json
import sys
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

MC = "1.21.1"
LOADER = "neoforge"
NEOFORGE = "21.1.268"
NAME = "ambergris"
UA = "generic-modpack-builder/1.0"
API = "https://api.modrinth.com/v2"
HERE = Path(__file__).resolve().parent

# Versions kept from the tested instance when Modrinth's newest release differs.
# polymorph 1.1.0 disables its JEI integration; 1.2.0 is the working beta.
PINS = {
    "polymorph": "1.2.0+1.21.1",
    "mezzconfig": "0.7.3",
}


def get(path, params=None):
    url = API + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def best_version(project, slug):
    versions = get(f"/project/{project}/version", {
        "loaders": json.dumps([LOADER]),
        "game_versions": json.dumps([MC]),
    })
    if not versions:
        return None
    pin = PINS.get(slug)
    if pin:
        for v in versions:
            if v["version_number"] == pin:
                return v
        raise SystemExit(f"pinned version not found for {slug}: {pin}")
    versions.sort(key=lambda v: v["date_published"], reverse=True)
    for wanted in ("release", "beta", "alpha"):
        for v in versions:
            if v["version_type"] == wanted:
                return v
    return versions[0]


def main():
    pack_version = sys.argv[1] if len(sys.argv) > 1 else "0.1.0"
    slugs = [l.strip() for l in (HERE / "mods-modrinth.txt").read_text().splitlines()
             if l.strip() and not l.startswith("#")]

    chosen = {}      # project_id -> (slug, version, reason)
    missing = []
    queue = [(s, "listed") for s in slugs]
    while queue:
        ref, reason = queue.pop(0)
        proj = get(f"/project/{ref}")
        if proj["id"] in chosen:
            continue
        v = best_version(proj["id"], proj["slug"])
        if v is None:
            missing.append(f"{proj['slug']} ({reason})")
            continue
        chosen[proj["id"]] = (proj["slug"], v, reason)
        for d in v["dependencies"]:
            if d["dependency_type"] == "required" and d.get("project_id"):
                queue.append((d["project_id"], f"needed by {proj['slug']}"))

    files, lines = [], []
    for slug, v, reason in sorted(chosen.values(), key=lambda t: t[0]):
        f = next((f for f in v["files"] if f["primary"]), v["files"][0])
        files.append({
            "path": f"mods/{f['filename']}",
            "hashes": {"sha1": f["hashes"]["sha1"], "sha512": f["hashes"]["sha512"]},
            "env": {"client": "required", "server": "required"},
            "downloads": [f["url"]],
            "fileSize": f["size"],
        })
        lines.append(f"{slug}\t{v['version_number']}\t{v['version_type']}\t{v['date_published'][:10]}\t{reason}")

    index = {
        "formatVersion": 1,
        "game": "minecraft",
        "versionId": pack_version,
        "name": NAME,
        "summary": "Light tech pack: Mekanism, AE2, Direwolf20 mods, inventory and map tools.",
        "files": files,
        "dependencies": {"minecraft": MC, "neoforge": NEOFORGE},
    }
    dist = HERE / "dist"
    dist.mkdir(exist_ok=True)
    out = dist / f"{NAME}-{pack_version}.mrpack"
    overrides = HERE / "overrides"
    override_files = []
    if overrides.is_dir():
        for path in sorted(overrides.rglob("*")):
            rel = path.relative_to(overrides)
            if path.is_file() and not any(part.startswith(".") for part in rel.parts):
                override_files.append((path, "overrides/" + rel.as_posix()))
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("modrinth.index.json", json.dumps(index, indent=2))
        for path, arcname in override_files:
            z.write(path, arcname)
    (dist / "resolved.txt").write_text("\n".join(lines) + "\n")
    print(f"{out}  ({len(files)} files, {len(override_files)} overrides)")
    print("\n".join(lines))
    if missing:
        print("NO 1.21.1 NEOFORGE BUILD:", ", ".join(missing))


if __name__ == "__main__":
    main()
