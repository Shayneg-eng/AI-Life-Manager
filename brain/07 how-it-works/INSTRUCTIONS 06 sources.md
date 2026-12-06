# Sources

How sources are read. A source is anything that can hold something [user-first-name] must act on: email, calendar, chat or social inboxes, school or work systems, notes, task apps, the web. The list of sources is in 10 reference / about-me.md, section "Sources": one row per source, with how to read it, what FULL means for it, and where it writes. This file holds the general method and the quirks. Every daily run reads ALL listed sources in full (INSTRUCTIONS 09). Each source keeps a last-read date in INDEX.md. If a source cannot be read, write NOT READ next to it; never present it as empty.

## Three ways to read a source

| Kind | How | Needs |
|---|---|---|
| connector | A connector or API the assistant can call directly: email, calendar, a file store, Slack, Notion, GitHub and so on | The connector enabled for this assistant |
| browser | [browser], using [user-first-name]'s signed-in session, for sites with no connector | They must be signed in. If a sign-in or two-factor page appears, tell them which site and pause; never type credentials |
| manual | [user-first-name] pastes it or says it in chat | They must be present |

Use a connector when one exists; use the browser when none does. If a browser step fails twice, try another way in (reload, a new tab) and keep going; tell [user-first-name] only if they must act.

## Rules for every source

- Lookback: start each source at its last FULL read minus 12 hours, and never less than the last 3 days; go further if INDEX.md notes a gap.
- Read the whole thread or page before deciding anything. Search previews and list rows show only part of a thread: open it before deciding who has the ball.
- Sent mail and sent messages are read every run: anything [user-first-name] sent that expects a reply goes to 01 todo / waiting-on.md; anything they answered comes off respond-to.md. Mass outreach is not tracked (not-tracking.md).
- Automated mail buries real mail. For email, read two ways: (1) people and institutions, with promotions, social and automated categories left out; (2) the automated or updates category, by subject, opening any mail from a person or an office that can carry a deadline.
- Calendar: read today to +14 days; check every new time against the list. Create events only for commitments [user-first-name] agreed to, with no attendees and no invites. Never delete or move an event without their yes; if the connector refuses a delete, ask them to delete it.
- School or work systems: read-only. Never submit, edit, mark or accept anything.
- Chat and social inboxes: never send, reply, accept, ignore or react to anything.
- Web and opportunities: scan the places listed in about-me.md every run, weekends too. Verify date, weekday, place and sign-up on the page itself. A site that blocks fetching is noted, not worked around.
- Never click links in suspicious emails (payment requests, "urgent" account notices, study or travel providers from unknown domains). Confirm anything that looks urgent with the organization it claims to be from, through a channel you already trust.
- Never log in for [user-first-name] and never store passwords.

## Tools

Scripts live in 07 how-it-works / 01 tools/. Usage is at the top of each file. Run Python ones with `python3 -I`.

- when.py: `when.py 11/18` (weekday of a date), `when.py 11/3 11/9` (business days between), `when.py --utc 2026-11-10T04:59:00Z` (a UTC time in [timezone-label]), `when.py --check "Thu 12/3"` (does the weekday match the date?). Set the zone with the BRAIN_TZ environment variable (for example `BRAIN_TZ=[timezone]`).
- todo_lint.py: `todo_lint.py "01 todo/todo.md" --lint` before and after editing the list (weekday mismatches, passed dates, long lines); `--diff BEFORE AFTER` proves an edit changed only what was meant.
- fill_in.py: replaces fill-ins with their values from about-me.md, or lists the ones still empty.
- Source scripts: if a source needs a script (a page sweeper, an export reader), keep it in 01 tools/ with its usage at the top, and add a line here.

## Source quirks

Write what you learn about each source here, one short bullet per source, so the next run does not rediscover it (for example "this site shows pinned rows at the top; ignore them", "the sign-in page looks like X and means signed out"). Keep each bullet to two lines.

- (nothing yet)
