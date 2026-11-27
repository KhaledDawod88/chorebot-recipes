#!/usr/bin/env python3
"""Collect the last 7 days of ./worklog entries (from daily_log.py) into one weekly status draft."""
import glob, os, sys
from datetime import date, timedelta

cut = date.today() - timedelta(days=6)
out = ["# Weekly status (draft)", ""]
for path in sorted(glob.glob(os.path.join("worklog", "*.md"))):
    try:
        y, m, d = map(int, os.path.basename(path)[:10].split("-"))
    except ValueError:
        continue
    if date(y, m, d) < cut:
        continue
    out.append(f"## {y}-{m:02d}-{d:02d}")
    out += [l.rstrip() for l in open(path, encoding="utf-8") if l.startswith("- ")]
    out.append("")
open("weekly_status.md", "w", encoding="utf-8").write("\n".join(out))
print("Wrote weekly_status.md. Edit it before you send it.")
