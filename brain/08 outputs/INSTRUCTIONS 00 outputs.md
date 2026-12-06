# 08 outputs: instructions

Things the assistant makes for [user-first-name] to use or send. Read this before reading or writing in this folder.

## Files

- Email and message drafts: `lastname_topic.md`, for example `smith_followup.md`. They stay after sending.
- One-off files made at their request (short write-ups, packets, prep sheets): a clear name with the date, for example `2026-12-03_smith_meeting_prep.md`.

## Rules

- Drafts are written in [user-first-name]'s voice, following their writing style: [style-skill] (if it is a skill name, load it; otherwise read 10 reference / writing-preferences.md). The assistant never sends them.
- Start each draft with one line: to, subject, and what it is for. Then the text.
- Before drafting to someone, open their file in 04 people and any related project in 02 projects. Check 01 todo / respond-to.md so the draft answers the real open question.
- When they send a draft, add a line at the top "Sent <date>". Move the matching line from 01 todo / respond-to.md to waiting-on.md if a reply is expected.
- Files older than 90 days go to 09 history / 02 archive in the weekly tidy.
- Large files (PDFs, images) can sit here; keep a one-line note about them in INDEX.md.

## Not here

Reference facts go in 10 reference. Notes about a person go in 04 people.
