#!/usr/bin/env python3
"""Append a timestamped line to a daily Markdown work log. Usage: python daily_log.py "what I did"
Log goes to ./worklog/YYYY-MM-DD.md. Good input for weekly status reports."""
import os, sys
from datetime import datetime

if len(sys.argv) < 2:
    sys.exit('Usage: python daily_log.py "what I did"')
now = datetime.now()
os.makedirs("worklog", exist_ok=True)
path = os.path.join("worklog", now.strftime("%Y-%m-%d") + ".md")
new = not os.path.exists(path)
with open(path, "a", encoding="utf-8") as f:
    if new:
        f.write(f"# Work log {now:%Y-%m-%d}\n\n")
    f.write(f"- {now:%H:%M} {' '.join(sys.argv[1:])}\n")
print("Logged to " + path)
