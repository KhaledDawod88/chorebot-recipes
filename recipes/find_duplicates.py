#!/usr/bin/env python3
"""List duplicate files in a folder tree by content hash. Never deletes anything."""
import hashlib, os, sys
from collections import defaultdict

root = sys.argv[1] if len(sys.argv) > 1 else "."
seen = defaultdict(list)
for d, _, files in os.walk(root):
    for n in files:
        p = os.path.join(d, n)
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        seen[h.hexdigest()].append(p)
groups = [v for v in seen.values() if len(v) > 1]
for g in groups:
    print("Same content:")
    for p in g:
        print("  " + p)
print(f"{len(groups)} duplicate group(s) found. Delete by hand after you check.")
