# GitHub Daily Bot

A small Python maintenance bot that checks Python files for syntax errors and
writes a daily report.

## What it does

- Runs every day using GitHub Actions.
- Checks Python files with Python's built-in `ast` module.
- Writes the results to `reports/daily-report.md`.
- Commits the report only when its contents have changed.
- Can also be started manually from the Actions tab.

## Run locally

```bash
python bot.py
```

## Schedule

The workflow runs at 06:30 UTC daily. GitHub Actions schedules use UTC.
You can also run it manually from **Actions → GitHub Daily Maintenance →
Run workflow**.

## Note

This starter project performs a real, lightweight maintenance check. It does
not create artificial or empty commits. GitHub may delay scheduled workflows
during busy periods.
