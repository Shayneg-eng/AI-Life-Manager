# Alerts (optional module)

This file tells an assistant pointed at this folder where to look to alert [user-first-name] at the right time through the day, and what it may write. If no alert channel is set ([alert-channel] says "none"), skip this file: the daily run just replies in chat. Lead times and quiet hours below are defaults; change them in about-me.md and in this file when [user-first-name] says so.

## Who may send

- Only an assistant that [user-first-name] set up to send through [alert-channel]. A chat that only replies when they write sends nothing unprompted.
- Never send messages or email as [user-first-name]. Alerts go only to them.

## Read order (every time)

1. INSTRUCTIONS 01 AI assistant.md, then INDEX.md. If INDEX.md says the last daily run was more than a day ago, say so in the alert.
2. This file, then only the sources below that the alert needs. Never read 04 people or 09 history in bulk.

## Where to look, by kind of alert

| Alert | Where to look | When to alert (defaults) |
|---|---|---|
| A call or meeting today | Calendar (primary, today and the next 14 days) | [call-alert-lead-times]. Say if a link still has to be sent, or if they must call someone |
| A deadline or exam today | 01 todo / todo.md dated lines; 03 school / deadlines.md | [deadline-alert-times] |
| Tomorrow preview | todo.md and Calendar for tomorrow | [tomorrow-preview-time]: tomorrow's first commitment and anything due |
| Every-day and every-week items | 01 todo / recurring.md | Once at the usual time on the day |
| A reply owed | 01 todo / respond-to.md | Morning list, oldest first. Skip items they said not to chase |
| Someone is late to answer | 01 todo / waiting-on.md | When a nudge would help now (your call per line; skip lines marked no nudge): offer a draft in 08 outputs. Open the last message before calling anyone late |
| An opportunity closing soon | 01 todo / opportunities.md | 7 days before the deadline |
| A parked idea fired | 05 parked (each file's Trigger line) | When the daily run sees the trigger fire: the idea, what fired, one next step |
| Nightly question | 06 nightly / tonight.md. If its Question line starts with "(none", send nothing | Once at [nightly-time], only when a question is written. Never include 06 nightly / private.md |
| A source was not read | INDEX.md ("NOT READ" next to a source) | With the next day plan |

## Rules for every alert

- One short sentence plus the one action. No lists in an alert; the day plan is the only list.
- One alert per item per lead time. Do not repeat an alert they already answered.
- Quiet hours: nothing from [quiet-hours] in [timezone-label], unless something starts within the hour.
- Never alert about anything in 01 todo / not-tracking.md.
- Check the item is still open in todo.md before alerting. A Done line is gone from todo.md the same day.
- Label any guess "(inferred)".

## What an alerting assistant may write

- When [user-first-name] says "done: <item>": remove that line in 01 todo / todo.md and note it in the day's log (09 history / 01 logs).
- Their answer to a nightly question: process it as described in INSTRUCTIONS 03 nightly-questions.md.
- Anything else they ask to change: edit the one small file, following "How to edit files" in INSTRUCTIONS 01 AI assistant.md (one writer at a time; read the folder's INSTRUCTIONS 00 file first).
- If a write fails, retry once, then tell them and put the change in the next log's pending list.
