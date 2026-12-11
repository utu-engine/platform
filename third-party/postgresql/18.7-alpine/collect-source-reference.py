#!/usr/bin/env python3
"""Retrieve pinned Alpine package recipes and their checksum-verified distfiles.

Only collect evidence from APKBUILD; never source or execute its shell code.
A missing or unsupported recipe/checksum is a review blocker, not a bypass.
"""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import re
import subprocess
import tarfile
import urllib.request
import urllib.error
from pathlib import Path

NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.+~-]*")
FILENAME = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.+~@-]*")
COMMIT = re.compile(r"[a-f0-9]{40}")
SUM = re.compile(r"[a-f0-9]{128}")
MAX_FILE = 768 * 1024**2


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True).stdout


def sha512(path):
    h = hashlib.sha512()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024**2), b""):
            h.update(chunk)
    return h.hexdigest()


def download(name, expected, target):
    for release in ("v3.25", "edge"):
        url = f"https://distfiles.alpinelinux.org/distfiles/{release}/{name}"
        try:
            h = hashlib.sha512()
            size = 0
            with urllib.request.urlopen(url, timeout=90) as r, target.open("wb") as f:
                if not r.geturl().startswith("https://distfiles.alpinelinux.org/"):
                    raise ValueError("Unexpected distfile redirect")
                for chunk in iter(lambda: r.read(1024**2), b""):
                    size += len(chunk)
                    if size > MAX_FILE:
                        raise ValueError("Distfile exceeds size budget")
                    h.update(chunk)
                    f.write(chunk)
            if h.hexdigest() != expected:
                raise ValueError("Distfile checksum mismatch: " + name)
            return {"url": url, "sha512": expected, "bytes": size}
        except (urllib.error.HTTPError, urllib.error.URLError, OSError, ValueError) as exc:
            target.unlink(missing_ok=True)
            print("Distfile attempt failed:", url, str(exc), flush=True)
    raise ValueError("No matching Alpine distfile: " + name)


def collect(repo, out, origin, version, commit):
    git(repo, "fetch", "--depth=1", "--filter=blob:none", "origin", commit)
    if git(repo, "rev-parse", "FETCH_HEAD").decode().strip() != commit:
        raise ValueError("Incorrect aports revision")
    paths = [f"{section}/{origin}" for section in ("main", "community", "testing")]
    paths = [p for p in paths if git(repo, "ls-tree", commit, p + "/APKBUILD").strip()]
    if len(paths) != 1:
        raise ValueError("Cannot identify a single recipe directory")
    recipe = paths[0]
    raw = git(repo, "archive", "--format=tar", commit, recipe)
    folder = out / origin / commit
    folder.mkdir(parents=True)
    (folder / "aports-recipe.tar").write_bytes(raw)
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as t:
        build = t.extractfile(recipe + "/APKBUILD").read().decode()
        members = {m.name.removeprefix(recipe + "/"):m for m in t.getmembers()
                   if m.isfile() and m.name.startswith(recipe + "/")}
        match = re.search(r'(?ms)^sha512sums="\s*(.*?)"\s*$', build)
        records = []
        if not match:
            # A package built entirely from the recipe itself needs no external
            # distfiles. Never equate a missing checksum block with no sources.
            if re.search(r"(?m)^\s*source(?:\+)?=", build):
                raise ValueError("Source declaration without supported sha512sums")
        else:
            seen = set()
            for line in match.group(1).splitlines():
                if not line.strip():
                    continue
                expected, name = line.split()
                if not SUM.fullmatch(expected) or not FILENAME.fullmatch(name) or name in seen:
                    raise ValueError("Invalid or duplicate checksum entry")
                seen.add(name)
                if name in members:
                    m = members[name]
                    data = t.extractfile(m).read()
                    if hashlib.sha512(data).hexdigest() != expected:
                        raise ValueError("Recipe-local checksum mismatch: " + name)
                    records.append({"name":name,"sha512":expected,"bytes":len(data),"kind":"recipe"})
                else:
                    target = folder / name
                    entry = download(name, expected, target)
                    records.append({"name":name,"kind":"distfile",**entry})
        # Version variables can be dynamic; preserve recipe and flag them for
        # manual review rather than evaluate untrusted shell.
        fields = {}
        for key in ("pkgname","pkgver","pkgrel","license"):
            m = re.search(r"(?m)^"+key+r"=(.*)$",build)
            fields[key] = m.group(1).strip().strip("'\"") if m else None
        version_match = fields["pkgname"] == origin and fields["pkgver"] is not None and fields["pkgrel"] is not None and fields["pkgver"]+"-r"+fields["pkgrel"] == version
        return {"origin":origin,"version":version,"aports_commit":commit,"recipe_path":recipe,
                "recipe_archive_sha256":hashlib.sha256(raw).hexdigest(),
                "literal_version_match":version_match,"recipe_fields":fields,
                "checksummed_sources":records,"status":"evidence_collected_pending_review"}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inventory", action="append", required=True, type=Path)
    p.add_argument("--origin", action="append", default=[])
    p.add_argument("--repo", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    args = p.parse_args()
    entries = set()
    for inv in args.inventory:
        for r in json.loads(inv.read_text())["packages"]:
            o,v,c = r["origin"],r["version"],r["aports_commit"]
            if not NAME.fullmatch(o) or not NAME.fullmatch(v) or not COMMIT.fullmatch(c):
                raise SystemExit("Malformed installed package provenance")
            if not args.origin or o in args.origin:
                entries.add((o,v,c))
    args.output.mkdir(parents=True,exist_ok=True)
    args.repo.mkdir(parents=True,exist_ok=True)
    git(args.repo,"init")
    git(args.repo,"remote","add","origin","https://github.com/alpinelinux/aports.git")
    git(args.repo,"config","remote.origin.promisor","true")
    git(args.repo,"config","remote.origin.partialclonefilter","blob:none")
    results, unresolved = [], []
    for o,v,c in sorted(entries):
        try:
            result=collect(args.repo,args.output,o,v,c)
            results.append(result)
            print("Collected",o,v,c,flush=True)
        except (OSError,ValueError,KeyError,subprocess.CalledProcessError,tarfile.TarError) as exc:
            unresolved.append({"origin":o,"version":v,"aports_commit":c,"error":str(exc)})
            print("Unresolved",o,v,str(exc),flush=True)
        (args.output/"source-evidence-index.json").write_text(json.dumps({"status":"pending_review","requested":len(entries),"collected":results,"unresolved":unresolved},indent=2)+"\n")
    print("Alpine source evidence:",len(results),"/",len(entries),"; unresolved:",len(unresolved))
    if unresolved:
        raise SystemExit("Incomplete Alpine source evidence")


if __name__=="__main__":
    main()
