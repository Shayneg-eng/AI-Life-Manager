# 07 how-it-works: instructions

The procedures the assistant follows. Read this before reading or writing in this folder.

## Files

| File | What it covers | Read when |
|---|---|---|
| INSTRUCTIONS 02 daily-run.md | The steps of the daily run, Work Mode and small requests | Every daily run, and whenever [user-first-name] asks what to do |
| INSTRUCTIONS 03 nightly-questions.md | Picking and processing the nightly question | Evening, or when they answer |
| INSTRUCTIONS 04 weekly-tidy.md | The weekly tidy and review | Once a week |
| INSTRUCTIONS 05 parked-ideas.md | Parked ideas and triggers | Parking an idea, or checking triggers |
| INSTRUCTIONS 06 sources.md | How sources are read: connectors, browser, manual, and quirks | When reading a source |
| INSTRUCTIONS 07 alerts.md | Where an alerting assistant looks, when it alerts, what it may write | Alert runs |
| INSTRUCTIONS 08 file-formats.md | Templates for every kind of file | Creating or changing a file |
| INSTRUCTIONS 09 run-checklist.md | The completeness gate for every daily run | Start and end of every daily run |
| INSTRUCTIONS 10 setup-interview.md | First-time setup: asks questions, fills in about-me.md and seeds the first lists | The first time, and when something big changes |
| 01 tools/ | when.py (weekdays, business days, time-zone conversion), todo_lint.py (date and format check for 01 todo / todo.md), fill_in.py (replace fill-ins with their values) | When a step needs a script |

INSTRUCTIONS 01 AI assistant.md sits at the top level, not here.

## Rules

- Each file covers one procedure. If a procedure grows past about 6 KB, split it and number the new file.
- When [user-first-name] changes how something works, change the one file that owns it and update the top-level instruction file and INDEX.md in the same turn.
- Do not copy a rule into several files. State it once and point to it.
- Numbers on instruction files are fixed. A new file takes the next free number.
- Every script has its usage written at the top of the file.

## Not here

Personal data, tasks and project status. This folder holds procedures only.
