#!/usr/bin/env python3
"""Collect exact Ubuntu source packages from APT-authenticated source indexes.

Run as root in a disposable copy of the inspected runtime image. Source
archives are downloaded, never unpacked, built or executed. This is source
evidence, not a declaration of distribution approval.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path("/source-evidence")
NAME = re.compile(r"[a-z0-9][a-z0-9+.-]*")
VERSION = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9.+:~\-]*")
SHA = re.compile(r"[0-9a-f]{64}")


def run(args, **kwargs):
    return subprocess.run(args, check=True, text=True, **kwargs)


def parse_control(text):
    for paragraph in text.split("\n\n"):
        fields = {}
        key = None
        for line in paragraph.splitlines():
            if line.startswith((" ", "\t")):
                if key:
                    fields[key] += "\n" + line.strip()
            elif ":" in line:
                key, value = line.split(":", 1)
                fields[key] = value.lstrip()
        if fields:
            yield fields


def hashes(stanza):
    records = {}
    for line in stanza.get("Checksums-Sha256", "").splitlines():
        if not line.strip():
            continue
        sha, size, name = line.split()
        if not SHA.fullmatch(sha) or not size.isdigit() or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.+~\-]*", name) or Path(name).name != name:
            raise ValueError("Invalid authenticated source file record")
        if name in records:
            raise ValueError("Duplicate source file record")
        records[name] = {"sha256": sha, "bytes": int(size)}
    if not records or not any(name.endswith(".dsc") for name in records):
        raise ValueError("Missing source checksum metadata")
    return records


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main():
    if os.getuid() != 0:
        raise SystemExit("Use a disposable runtime container as root")
    ROOT.mkdir(parents=True, exist_ok=True)
    inventory = Path("/input/source-index.tsv").read_text()
    (ROOT / "requested-source-inventory.tsv").write_text(inventory)
    sources = set()
    for line in inventory.splitlines():
        pkg, version = line.split("\t")
        if not NAME.fullmatch(pkg) or not VERSION.fullmatch(version):
            raise SystemExit("Malformed source package identity")
        sources.add((pkg, version))
    if len(sources) != len(inventory.splitlines()):
        raise SystemExit("Duplicate requested source package")
    # Only the official Ubuntu source configuration of this same image.
    # Keep all existing Signed-By, URI, Suite and Component restrictions.
    apt_source = Path("/etc/apt/sources.list.d/ubuntu.sources")
    content = apt_source.read_text()
    if not re.search(r"^Types:\s+deb(?:\s+deb-src)?$", content, re.M):
        raise SystemExit("Unexpected Ubuntu APT source configuration")
    apt_source.write_text(re.sub(r"^Types:\s+deb$", "Types: deb deb-src", content, flags=re.M))
    run(["apt-get", "update", "-o", "Acquire::Retries=3"])
    rows = []
    errors = []
    for pkg, version in sorted(sources):
        try:
            output = run(["apt-cache", "showsrc", pkg], capture_output=True).stdout
            candidates = [s for s in parse_control(output)
                          if s.get("Package") == pkg and s.get("Version") == version]
            if not candidates:
                raise ValueError("Exact source version unavailable")
            records = hashes(candidates[0])
            if any(hashes(s) != records for s in candidates[1:]):
                raise ValueError("Conflicting source checksum records")
            target = ROOT / "archives" / pkg / version.replace(":", "_")
            target.mkdir(parents=True, exist_ok=False)
            # APT uses the authenticated source index to locate the exact files.
            run(["apt-get", "source", "--only-source", "--download-only", "-o", "Acquire::Retries=3",
                 pkg + "=" + version], cwd=target)
            if {p.name for p in target.iterdir()} != set(records):
                raise ValueError("Unexpected or missing downloaded source members")
            for name, metadata in records.items():
                path = target / name
                if not path.is_file() or path.is_symlink() or path.stat().st_size != metadata["bytes"] or digest(path) != metadata["sha256"]:
                    raise ValueError("Downloaded source archive SHA-256 mismatch: " + name)
            rows.append({"source": pkg, "version": version, "directory": str(target.relative_to(ROOT)),
                         "files": records, "status": "verified"})
            print("Verified:", pkg, version, flush=True)
        except (ValueError, OSError, subprocess.CalledProcessError) as exc:
            errors.append({"source": pkg, "version": version, "error": str(exc)})
            print("Unresolved:", pkg, version, str(exc), flush=True)
    report = {"schema": 1, "status": "pending_review", "scope": "Ubuntu runtime source archive evidence",
              "requested": len(sources), "verified": len(rows), "unresolved": errors, "sources": rows}
    (ROOT / "source-index.json").write_text(json.dumps(report, indent=2) + "\n")
    print("Source archive evidence:", len(rows), "/", len(sources), "verified;", len(errors), "unresolved")
    if errors:
        raise SystemExit("Source evidence incomplete; see source-index.json")


if __name__ == "__main__":
    main()
