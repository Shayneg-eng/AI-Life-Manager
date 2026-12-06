# Daily run

Runs once a day when [user-first-name] checks in (or on a schedule they set). Every run is a FULL sweep of every source listed in 10 reference / about-me.md, section "Sources", every day, weekends included. What FULL means and when the run counts as finished is in INSTRUCTIONS 09 run-checklist.md. Sources that need a signed-in browser need [user-first-name] to be present.

## Steps

1. Read "INSTRUCTIONS 01 AI assistant.md", then INDEX.md, then INSTRUCTIONS 09 run-checklist.md, then yesterday's log. Note the date of the last run.
2. Sweep every source in full as described in INSTRUCTIONS 09, using the how-to in INSTRUCTIONS 06 sources.md and the "How to read" column in about-me.md. Do the browser sources first, then connectors, then the web. Keep going until every source is covered (INSTRUCTIONS 09, "The rule"). If something only [user-first-name] can fix blocks a source, tell them at once, carry on with the rest and come back to it when they have fixed it. Never present a skipped source as empty.
3. Read 01 todo / not-tracking.md. Update the files in 01 todo from what you found: todo.md, respond-to.md (new messages they owe a reply to; remove ones they have answered, using sent mail and sent messages), waiting-on.md, and opportunities.md. Add a new line only if it is a real action, with who, what and when, and only if it is not on the not-tracking list.
4. For sources with "Log people" = yes, log every conversation in 04 people (INSTRUCTIONS 09). If the school module is on, update 03 school / grades.md (INSTRUCTIONS 09).
5. Check every file in 05 parked against what you found (see INSTRUCTIONS 05 parked-ideas.md). If a trigger fired, record it for the alert.
6. Cross-check the calendar against the list: clashes, exams or deadlines that overlap other commitments, missing events for dated items.
7. Build the day from 01 todo only: at most 3 priorities first, ranked against goals.md, then the rest by date. Include what is due in the next 7 days, replies owed (oldest first), and any waiting-on line where a nudge would help now (your call per line; offer a draft). For a task with a Friction ending, offer its micro-step.
8. Go through the completion gate in INSTRUCTIONS 09. Only then write today's log to 09 history / 01 logs / YYYY-MM-DD.md: the source table, a short summary and a carry-over block (what is open, what was answered). Keep it under 3 KB. Before writing any time in the log or INDEX.md, check the real clock; never estimate it.
9. Update INDEX.md: last daily run (complete or INCOMPLETE and which sources), each source's last-read date and note.
10. Tell [user-first-name] the result: the short day plan, any fired trigger, and any NOT READ warning. Start the reply with the source table. If an alert channel is on ([alert-channel]), send the same short plan there (INSTRUCTIONS 07).

## Rules

- Weekends are full runs too.
- Read only what the step needs. Do not read 09 history in bulk. Do not read 04 people in bulk; open a person's file when their name comes up.
- Record work the moment it is done, not at the end of the day.
- Never send email or messages for [user-first-name]. Drafts go in 08 outputs.
- Compute dates; do not estimate.
- If a write fails, retry once, then list the pending change in today's log so the next run applies it first.

## Between runs: Work Mode and small requests

- Work Mode ("work mode", "what should I do", "what's next"): build the queue from 01 todo only, plus today's calendar. Three tiers: 1 must do today (time-fixed first), 2 quick wins of about 15 minutes with the ball on their side, 3 the rest with a first micro-step.
  - Open with the full must-do list. The first thing in the reply is every tier 1 must-do, written out in full: a numbered list, one line each, with the exact action, who, the time or date, and why it is a must. Say the order you will take them in. Never show only a count or only the first task.
  - After that list, show the tier 2 and tier 3 counts in one line, then start at must-do 1 and go down the list one task at a time, ending each with done / skip / later. When the must-dos are finished, move to tier 2, then tier 3.
  - If a date on a must-do is a guess, say so on that line.
  - Things waiting on others appear as one line. Never sweep sources in Work Mode; say the list was read at what time and when the last daily run was.
- Record each finished task the moment it is done, even if they do not say "done" but describe it: update 01 todo, the person or project file, and today's log in the same turn. Take their word for what they did.
- Capture ("add...", "remind me...", "I finished..."): change only that line in 01 todo, tell them the exact line and any guess (date, section).
- Draft ("draft an email to..."): read the person's file and the real thread first, write to 08 outputs, show it in chat, never send. When they say it went out, mark the file Sent and move the line to waiting-on.md if a reply is expected.
- Quick check ("check my email now"): read only that source; say clearly that only that source was read; move its last-read date only if it was read as fully as in a run (INSTRUCTIONS 09).
- Who has the ball: before calling anyone late or suggesting a nudge, open the last message in the thread. Whether and when to offer a follow-up draft is your call per thread: weigh the last message, the person and the stakes; count days with when.py. Never offer one where not-tracking.md or the line says no follow-up.
