# automation-recipes

Five small scripts that remove boring office chores. Each one is a single file you can read in two minutes.

**What it is:** copy-and-run Python scripts, standard library only, no installs, no internet.
**When to use it:** you do the same file or report chore every week.

## 3 steps

1. Install Python 3.8 or newer.
2. Pick a recipe from the table below.
3. Run it with `python recipes/NAME.py ...`. Read the first lines of the file for what it does.

| Recipe | What it does | Run |
|---|---|---|
| `rename_by_date.py` | Prefix files with their modified date. Dry run first. | `python recipes/rename_by_date.py FOLDER` then add `--apply` |
| `merge_csv.py` | Merge all CSVs in a folder, add a `source_file` column, skip files with a different header. | `python recipes/merge_csv.py FOLDER merged.csv` |
| `find_duplicates.py` | List files with identical content. Deletes nothing. | `python recipes/find_duplicates.py FOLDER` |
| `daily_log.py` | Add a timestamped line to today's work log. | `python recipes/daily_log.py "tested the login flow"` |
| `weekly_status.py` | Collect the last 7 days of the log into a status draft. | `python recipes/weekly_status.py` |

## Safety rules built in

- Anything that changes files is a dry run by default.
- Nothing is ever deleted.
- Mismatched data is reported and skipped, never guessed.

Tested on Python 3.11 with sample folders. By Khaled Dawod. MIT license.
