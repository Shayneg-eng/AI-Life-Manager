# Run checklist (the completeness gate for every daily run)

The rule: every run is a FULL sweep of every source in about-me.md, every day, weekends included. No "lighter" run, no skipped source. This file is the one place that says what FULL means and when a run is finished. INSTRUCTIONS 02 daily-run.md gives the order of steps; INSTRUCTIONS 06 sources.md gives the how-to and quirks. If [user-first-name] wants a lighter rhythm (for example weekdays only), they say so and this paragraph is edited.

## The rule

- The run is not finished, the log not written and the alert not sent until every box in "Completion gate" is ticked.
- Every run always covers everything. Keep going until every box below is ticked: no time limit, no stopping because the run is long or late. Long sources are worked through in batches until done.
- If a tool fails, retry or use another way in. If only [user-first-name] can fix it (signed out, a two-factor prompt), tell them at once which source and what they must do, finish every other source, then wait and finish that source in the same run once they have fixed it. Only if they say to stop for now: mark the source NOT READ in INDEX.md (keep its old date), mark the run INCOMPLETE, and do that source first in the next run.
- Never present a skipped or partial source as empty. Never say "done" for an INCOMPLETE run.
- Read the whole thread or page before deciding anything. Previews are not reads.

## What FULL means, source by source

Each source has a row in 10 reference / about-me.md, section "Sources", with a column "FULL means". Use that. If the row is blank, the default is:

- Read everything new back to the last FULL read minus 12 hours, and never less than the last 3 days. Open whole threads. Include the sent side (sent mail, sent messages).
- Write what you found to the files named in the row's "Writes to" column (usually 01 todo files and 04 people).
- Read-only: change nothing in the source.

Special cases:

- Email: both reads described in INSTRUCTIONS 06 (people and institutions; automated), inbox and sent, every subject in the automated category, not just the first page.
- Calendar: every event today to +14 days, cross-checked against 01 todo / todo.md and other commitments.
- Web and opportunities: every place listed in about-me.md, every run and every day. Writes 01 todo / opportunities.md.
- School module (if on): the grades page of every course, every run, compared with the sweep. After every run, 03 school / grades.md shows every course's current score and the time it was read.

## Conversation logging (optional module, per source)

For every source with "Log people" = yes in about-me.md (a chat or social inbox, for example):

1. Read the source fresh every time. Whose turn it is comes from the source, not from earlier notes. A sign-in or verification page means NOT READ: tell [user-first-name] and never type credentials.
2. Go through the conversation list (every folder or tab the source has: main, other, requests). Use the unread filter first, then keep scrolling until conversations are older than the last scan in INDEX.md (minus 12 hours, never less than the last 3 days). Also open every conversation where respond-to.md or waiting-on.md has a line from this source, to check whose turn it is now. Open EVERY conversation in that range and read the whole new part of the thread: scroll up to the last message already logged in that person's file.
3. Log every conversation in 04 people. Open the person's file or create First_Last.md (INSTRUCTIONS 00 people.md). Add a dated note: what they said, what [user-first-name] said, anything promised, dates, links and contact details given in the chat, and whose turn it is. Add new people to 04 people / index.md. A mass or automated message gets one line.
4. Route actions (check not-tracking.md first): the last message is theirs and needs an answer, add to respond-to.md; [user-first-name] sent last and expects an answer, add to waiting-on.md; a dated commitment, add to todo.md.
5. Backfill: until INDEX.md says "backfill: complete" for that source, also log older conversations, newest first, at least 25 per run, and write in INDEX.md how far back you got.
6. Never send, reply, accept, ignore or react to anything.

## Completion gate (tick every box before the log and the alert)

- [ ] Each source in about-me.md is FULL (NOT READ only if [user-first-name] said to stop for now; then the run is INCOMPLETE)
- [ ] Every conversation in range for "Log people" sources has a dated note in its person file; 04 people / index.md updated
- [ ] Every reply owed is in respond-to.md; waiting-on.md updated from sent mail and sent messages
- [ ] School module (if on): grades page read for every course and grades.md updated
- [ ] opportunities.md updated, with a first line "Scanned <date>: N new, M expired" (none found is written, not left blank)
- [ ] todo.md checked with todo_lint.py before and after editing
- [ ] Parked triggers checked; calendar cross-checked
- [ ] Log written with the source table below; INDEX.md updated ("Last daily run: ... complete" or "INCOMPLETE: <sources>")
- [ ] The reply to [user-first-name] starts with the source table

## Source table (top of the log and of the reply)

| Source | Status (FULL, PARTIAL or NOT READ) | Counts and what changed |
|---|---|---|

Counts to include: conversations opened, people files created or updated, replies owed added, backfill position (for logging sources); courses with grades read (school module); new and expired (opportunities).
