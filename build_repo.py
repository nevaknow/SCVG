#!/usr/bin/env python3
"""Generate a flat APT repository without installing or executing packages."""
from pathlib import Path
import subprocess
import hashlib
import gzip
import bz2
import lzma
import re
from datetime import datetime, timezone
from email.utils import format_datetime

ROOT = Path(__file__).resolve().parent
DEBS = ROOT / "debs"

def main():
    files = sorted(DEBS.rglob("*.deb"))
    for f in files:
        if not re.fullmatch(r"[A-Za-z0-9._+~/\-]+", f.relative_to(ROOT).as_posix()):
            raise SystemExit(f"Use ASCII filenames without spaces: {f.name}")
        if f.is_symlink():
            raise SystemExit(f"Symlinks are not supported: {f.name}")
    data = subprocess.check_output(
        ["dpkg-scanpackages", "--multiversion", "debs", "/dev/null"], cwd=ROOT
    )
    architectures = sorted(set(re.findall(r"^Architecture: (\S+)$", data.decode("utf-8"), re.M)))
    architectures = [a for a in architectures if a != "all"] or ["iphoneos-arm64"]
    indexes = {
        "Packages": data,
        "Packages.gz": gzip.compress(data, mtime=0),
        "Packages.bz2": bz2.compress(data),
        "Packages.xz": lzma.compress(data),
    }
    for name, payload in indexes.items():
        (ROOT / name).write_bytes(payload)
    lines = [
        "Origin: SCVG",
        "Label: SCVG",
        "Suite: stable",
        "Codename: stable",
        "Version: 1.0",
        "Architectures: " + " ".join(architectures),
        "Components: main",
        "Description: SCVG - iOS jailbreak packages",
        "Date: " + format_datetime(datetime.now(timezone.utc), usegmt=True),
    ]
    for label, algorithm in (("MD5Sum", "md5"), ("SHA1", "sha1"), ("SHA256", "sha256"), ("SHA512", "sha512")):
        lines.append(label + ":")
        for name, payload in indexes.items():
            lines.append(f" {hashlib.new(algorithm, payload).hexdigest()} {len(payload)} {name}")
    (ROOT / "Release").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"SCVG: indexed {len(files)} DEB file(s).")

if __name__ == "__main__":
    main()
