# Setup interview (first time, and when something big changes)

Fills in 10 reference / about-me.md by asking [user-first-name] questions, so they do not have to edit a table by hand. Run it when INDEX.md says "Set up on: not yet", when they say "set me up", or when a big change happens (new school year, new job, new tools).

## How to run it

1. Read INSTRUCTIONS 01 AI assistant.md and about-me.md. Skip any row whose value is already filled in.
2. Say in one sentence what is starting and that it takes about 10 minutes.
3. Ask in groups of at most four questions, using the interface's multiple-choice question tool if there is one (people can always type their own answer). Never ask what the connected tools can tell you (the time zone from the calendar, the email address from the email connector); look it up and confirm in one line.
4. Write each answer into about-me.md right away, changing only that row.
5. Do not guess. If they skip a question, leave "FILL IN" and move on; the assistant asks again the first time the value is needed.

## The groups

1. Who: name, first name or what to call them, what they do (student, working, both, other), time zone.
2. Where things live and how edits work: where this folder is stored, edit method, whether they want diffs shown after each change.
3. How the assistant talks and writes: browser to use for signed-in sites, alert channel (or none), writing style (a skill name or a short description; offer to build writing-preferences.md from three samples of their writing).
4. Sources: ask "where do things you must act on show up?" Offer the examples table in about-me.md (email, calendar, chat apps, school or work systems, task apps, social inboxes, the web). For each one they pick: connector, browser or manual; which items count; whether to log people; what FULL means. Check which connectors are actually available before promising one.
5. Rhythm: which day for the weekly tidy, whether to use nightly questions and at what time, quiet hours, alert lead times (only if an alert channel is set).
6. Content: three goals (this year, this season, longer term) for goals.md; every-day habits for recurring.md; anything they said not to track for not-tracking.md; any active projects (one file each in 02 projects).
7. Modules: keep or remove 03 school, nightly questions, alerts, people logging. Removing means deleting the folder or file and editing INSTRUCTIONS 01, INSTRUCTIONS 00 how-it-works and INDEX.md in the same turn.

## Finish

- Run `fill_in.py --check` (or read about-me.md) and list any value still "FILL IN".
- Set "Set up on" in INDEX.md to today's date.
- Offer a first daily run, and say plainly which sources the run can and cannot read yet.
