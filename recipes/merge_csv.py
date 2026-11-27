#!/usr/bin/env python3
"""Merge every CSV in a folder into one file. Adds a source_file column.
Files with different headers are reported and skipped, never guessed."""
import csv, glob, os, sys

folder = sys.argv[1] if len(sys.argv) > 1 else "."
out = sys.argv[2] if len(sys.argv) > 2 else "merged.csv"
header, rows, skipped = None, [], []
for path in sorted(glob.glob(os.path.join(folder, "*.csv"))):
    if os.path.abspath(path) == os.path.abspath(out):
        continue
    with open(path, newline="", encoding="utf-8-sig") as f:
        data = list(csv.reader(f))
    if not data:
        continue
    if header is None:
        header = data[0]
    if data[0] != header:
        skipped.append(os.path.basename(path)); continue
    rows += [r + [os.path.basename(path)] for r in data[1:]]
if header is None:
    sys.exit("No CSV files found.")
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(header + ["source_file"]); w.writerows(rows)
print(f"Merged {len(rows)} rows into {out}.")
if skipped:
    print("Skipped (different header): " + ", ".join(skipped))
