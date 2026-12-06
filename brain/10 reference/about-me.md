# About me (and the fill-in values for this whole folder)

This is the most important file in the brain. It has three parts:

1. **Fill-in values**: one table that gives every fill-in its value. The instruction files say things like "[user-first-name]" or "[browser]"; the assistant looks the value up here. To make the folder yours, fill in the Value column (or let the assistant do it: INSTRUCTIONS 10 setup-interview.md).
2. **Sources**: the list of places the daily run reads. Add, change or remove rows to fit your life.
3. **About me**: a few lines of background the assistant can use when drafting.

A value of `FILL IN` means "not set yet". The assistant asks once, writes the answer here, and does not ask again. Rows with a default value work as they are; change them if you want.

Want the brackets gone from every file? Run `fill_in.py` (07 how-it-works / 01 tools). It reads this table and writes a copy of the folder with every fill-in replaced. This file keeps its brackets either way, so you can change a value and run it again.

## 1. Fill-in values

| Fill-in | Value | What it means |
|---|---|---|
| [user-name] | FILL IN | Full name, as you sign things |
| [user-first-name] | FILL IN | What the assistant calls you in these files and in drafts |
| [user-email] | FILL IN | Your main email address (used only to recognize your own mail) |
| [timezone] | FILL IN | Your time zone name, for example America/New_York, Europe/London, Asia/Tokyo. Used by when.py |
| [timezone-label] | FILL IN | How you write your time zone in text, for example US Eastern, UK time |
| [date-format] | Ddd M/D | How dates are written: Ddd = weekday, M/D = month/day. Change to Ddd D/M if you write day first |
| [date-example] | Thu 12/3 | An example of a date in that format (change it if you change the format) |
| [time-format] | 3:30pm | An example of how times are written (3:30pm or 15:30) |
| [brain-location] | FILL IN | Where this folder lives, for example "my Google Drive folder called Brain", "a folder on my laptop", "a Notion workspace" |
| [edit-method] | in place | How files are changed: `in place` (local folders, git, most storage) or `replace-and-keep-old` (needed when the storage cannot overwrite a text file, such as the Google Drive connector) |
| [show-diffs] | yes | `yes` = the assistant shows what changed after every file edit; `no` = it only says what it changed |
| [browser] | FILL IN | Which browser the assistant uses for sites with no connector, for example "Claude in Chrome", "the built-in browser", "none (manual only)" |
| [alert-channel] | none | Where alerts are sent, for example "none", "Claude app notifications", "a text-message bridge", "a Slack DM to me". `none` turns INSTRUCTIONS 07 off |
| [style-skill] | FILL IN | Your writing style: the name of a style skill, or the words "writing-preferences.md" to use 10 reference / writing-preferences.md |
| [school-system] | none | The school or learning system if you use one (for example Canvas, Blackboard, Moodle, Google Classroom). `none` turns the 03 school module off |
| [weekly-tidy-day] | Sunday | Day of the weekly tidy |
| [nightly-time] | 8pm | Time of the nightly question. Write `off` to turn nightly questions off |
| [quiet-hours] | 11pm to 7am | No alerts in this window |
| [call-alert-lead-times] | 60 minutes before, and 10 minutes before | When to alert before a call or meeting |
| [deadline-alert-times] | 8am on the day; again 3 hours before the due time if still open | When to alert about a deadline or exam |
| [tomorrow-preview-time] | 9pm | When to send the "tomorrow" preview |

To add a fill-in of your own: write it in square brackets in an instruction file, add a row here, and give it a value.

## 2. Sources

One row per place the daily run reads. "FULL means" is what the run must read before it can say the source is done; if it is blank, the default in INSTRUCTIONS 09 applies. "Log people" = yes means every conversation in this source gets a note in 04 people (good for chat and social inboxes). Delete the example rows when you add your own.

| # | Source | Kind (connector, browser, manual) | How to read | FULL means | Writes to | Log people |
|---|---|---|---|---|---|---|
| 1 | FILL IN (your main email) | connector | FILL IN (name of the email connector, or the web address) | Inbox and sent, back to last read minus 12 hours (at least 3 days) | 01 todo files | no |
| 2 | FILL IN (your calendar) | connector | FILL IN | Today to +14 days, cross-checked against the list | 01 todo / todo.md | no |
| 3 | Web and opportunities | connector or browser | Web search and these places: FILL IN (a few sites or newsletters worth scanning) | Every place listed, every run | 01 todo / opportunities.md | no |

### Example rows to copy from (delete when done)

| Source | Kind | How to read | Notes |
|---|---|---|---|
| Work or school email (Outlook, Gmail, other) | connector or browser | Connector if one is enabled; else the web mail page in a signed-in browser | Read the sent side too |
| Shared calendar | connector | Calendar connector | Never create events with attendees |
| Slack or Teams | connector or browser | Workspace connector, or the web app | Log people = yes if you want a note per person |
| Social inbox (LinkedIn, Instagram, X, Discord) | browser or manual | The messages page in a signed-in browser | Log people = yes. Never reply or accept |
| School system (Canvas, Blackboard, Moodle, Google Classroom) | browser or connector | Course pages and grades pages | Read-only. Turns on the 03 school module |
| Task app (Todoist, Things, Notion, Linear, Jira) | connector | Its connector | Copy only the lines you must act on into 01 todo |
| Notes or docs (Notion, Drive, Obsidian vault) | connector or manual | Its connector or a folder | Read the pages you list; do not read everything |
| Code host (GitHub, GitLab) | connector | Its connector | Notifications, review requests, assigned issues |
| Text messages or voice notes | manual | You paste or dictate them | |
| Anything else | | | |

## 3. About me

Short facts the assistant can use when drafting or filling forms. Date each line. Longer material goes in resume-facts.md and standard-answers.md.

- What I do (student, working, both, other): FILL IN
- What I am working toward right now: FILL IN
- People the assistant will see often (family, manager, mentor), in one line each, with how to treat their messages: (optional)
- Things I never want the assistant to do or bring up: (optional; also add them to 01 todo / not-tracking.md)
