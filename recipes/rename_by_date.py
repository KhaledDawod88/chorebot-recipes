#!/usr/bin/env python3
"""Rename files in a folder to YYYY-MM-DD_name.ext using each file's modified date.
Dry run by default. Add --apply to really rename."""
import argparse, os, sys
from datetime import datetime

a = argparse.ArgumentParser(description=__doc__)
a.add_argument("folder")
a.add_argument("--apply", action="store_true")
args = a.parse_args()
for name in sorted(os.listdir(args.folder)):
    path = os.path.join(args.folder, name)
    if not os.path.isfile(path) or name[:4].isdigit() and name[4] == "-":
        continue
    stamp = datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d")
    new = os.path.join(args.folder, f"{stamp}_{name}")
    print(f"{name} -> {os.path.basename(new)}")
    if args.apply and not os.path.exists(new):
        os.rename(path, new)
if not args.apply:
    print("Dry run. Nothing renamed. Add --apply to do it.")
