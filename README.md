# AI Life Manager

A blank, ready-to-fill "second brain" (an AI life manager) that an AI assistant runs for you. It is a folder of plain text files that holds your to-do list, projects, people, deadlines, ideas and daily routine, plus a set of written instructions that tell the assistant exactly how to keep it all accurate. You talk to the assistant ("what should I do today?", "add dentist on Friday at 3", "draft a reply to Sam"), and it reads and writes the files for you.

Nothing in this template is about any particular person, school, employer or app. Every personal detail is a **fill-in** (a name in square brackets, like `[user-first-name]`) with its value in one file, `brain/10 reference/about-me.md`. Every place the assistant should look (email, calendar, chat apps, school or work systems, the web) is a row in a **Sources** table in that same file, so you can plug in whatever you use and leave out what you do not.

**Read this whole file once before you start. It takes about ten minutes and saves hours.**

---

## Contents

1. [What you get](#1-what-you-get)
2. [What you need](#2-what-you-need)
3. [Quick start (about 30 minutes)](#3-quick-start-about-30-minutes)
4. [The big ideas](#4-the-big-ideas)
5. [Folder map](#5-folder-map)
6. [Setup, step by step](#6-setup-step-by-step)
7. [Fill-in reference](#7-fill-in-reference)
8. [Choosing and adding sources](#8-choosing-and-adding-sources)
9. [Optional modules: keep or remove](#9-optional-modules-keep-or-remove)
10. [Daily use: what to say](#10-daily-use-what-to-say)
11. [Where to store it (and the edit method)](#11-where-to-store-it-and-the-edit-method)
12. [The scripts](#12-the-scripts)
13. [Privacy and safety](#13-privacy-and-safety)
14. [Customizing and extending](#14-customizing-and-extending)
15. [Troubleshooting](#15-troubleshooting)
16. [FAQ](#16-faq)
17. [What is in this repository](#17-what-is-in-this-repository)

---

## 1. What you get

- **One place for everything you have to act on.** A single to-do file, plus lists of replies you owe and things other people owe you.
- **A daily run.** Once a day you say "let's do today's run" and the assistant reads every source you listed, updates your lists, checks your calendar against them, and gives you a short plan: at most three priorities, then the rest by date.
- **Work Mode.** You say "work mode" and it first writes out every must-do for today, so you know what is coming, then walks you through them one at a time (done, skip or later).
- **Memory that does not forget.** Projects, people, parked ideas, goals, answered questions and a short log for each day. The assistant reads yesterday's log before it asks you anything, so it does not ask twice.
- **Ideas that wait.** An idea that is not ready gets a "trigger" the assistant can check ("when Sam replies", "after Jan 15", "when a call for papers opens"). When the trigger fires, you hear about it.
- **Optional extras.** A nightly question, a weekly tidy, alerts before calls and deadlines, and a school module for courses and grades.
- **Safety rails written into the rules.** It never sends messages for you, never deletes anything, never types a password, never clicks suspicious links, and says plainly what it did not read.

## 2. What you need

1. **An AI assistant that can read and write files and, ideally, reach your apps.** The instructions were written for Claude (for example a Claude Project with connectors, or Claude Code), but they are plain text and any capable assistant with file access can follow them. The more of your apps it can read (email, calendar, chat, notes), the more useful the daily run is. Apps without a connector can be read through a signed-in browser or pasted in by you.
2. **A place to keep the folder.** A cloud folder the assistant can reach (such as Google Drive through a connector), a folder on your computer, or a git repository. See [section 11](#11-where-to-store-it-and-the-edit-method).
3. **About 30 minutes** for first-time setup. The assistant does most of the typing.
4. **Python 3 (optional)** if you want the three small scripts in `brain/07 how-it-works/01 tools/`.

You do **not** need to know how to code.

## 3. Quick start (about 30 minutes)

1. **Copy the `brain/` folder** to wherever you keep files (a Drive folder, a laptop folder). Rename it if you like ("Brain", "Life", your name).
2. **Create an AI project or assistant** and paste the contents of [`PROJECT-INSTRUCTIONS.md`](PROJECT-INSTRUCTIONS.md) (below the line) into its instructions. Fill in the one place that says where your brain lives.
3. **Connect the assistant to the folder** (Drive connector, folder access, or file tools) and to any apps you want it to read (email, calendar).
4. **Say: "Set me up."** The assistant reads `INSTRUCTIONS 10 setup-interview.md`, asks you a few short questions, and fills in `about-me.md` for you.
5. **Say: "Let's do today's run."** Watch the first run. Tell it what is wrong. When you say "change how this works", it edits the instruction files for you.

That is it. Everything below explains how it works so you can bend it to your life.

## 4. The big ideas

**One source of truth.** The folder is the only copy. Not a second list in your head, not a note on your phone. If it is not in the folder, the assistant does not know about it.

**The instructions are files too.** Every folder has an `INSTRUCTIONS 00 <folder>.md` that says what belongs there and what does not. The top-level `INSTRUCTIONS 01 AI assistant.md` says how to use the whole thing. Because the rules are text files, you change a rule by telling the assistant, and it edits the file. The next session, and any other assistant you point at the folder, follows the new rule.

**Fill-ins keep it personal without touching the rules.** The rules say `[user-first-name]` and `[browser]`; your answers live in `10 reference/about-me.md`. Change your answer once and every rule follows. If you prefer, `fill_in.py` writes a copy of the folder with every bracket replaced.

**Sources are a table, not a recipe.** The daily run reads every row of the Sources table. Add a row for each place you get things you must act on. Remove rows you do not use. Nothing else changes.

**Small files, one fact one home.** A reply you owe is in `respond-to.md` and nowhere else. A task is in `todo.md` and not copied into the project file. This keeps the assistant from contradicting itself.

**Never delete, never send.** Finished things move to an archive. Drafts go in a drafts folder and you send them yourself.

**Honest about coverage.** Every run starts with a table of what was read in full, what was partly read, and what was not read. A source that could not be read is never reported as "empty".

**You never edit by hand.** You talk; the assistant changes files and tells you the exact line it changed.

## 5. Folder map

```
brain/
├── INSTRUCTIONS 01 AI assistant.md    Read first, every time
├── INDEX.md                           One line per file; when each source was last read
├── goals.md                           What you care about (the assistant ranks tasks against this)
├── 01 todo/                           to-do list, replies owed, waiting-on, opportunities, recurring, not-tracking
├── 02 projects/                       one file per active project
├── 03 school/                         OPTIONAL: courses, grades, deadlines
├── 04 people/                         one file per person that matters
├── 05 parked/                         ideas waiting for a trigger
├── 06 nightly/                        OPTIONAL: nightly question and your answers
├── 07 how-it-works/                   the procedures (INSTRUCTIONS 02 to 10) and tools/
├── 08 outputs/                        drafts and one-off files the assistant made for you
├── 09 history/                        01 logs (one per day) and 02 archive (never read)
└── 10 reference/                      about-me.md (fill-ins + sources), resume facts, writing style, links
```

| Folder | Why it exists | Remove it if |
|---|---|---|
| 01 todo | The core. Everything you must act on | Never |
| 02 projects | Status and next action for work that is under way | You have no multi-step projects |
| 03 school | Courses, grades, deadlines | You are not a student |
| 04 people | Context on the people you deal with, and logs of conversations | You do not want people notes |
| 05 parked | Ideas with a checkable trigger | You do not park ideas |
| 06 nightly | One reflective or planning question each evening | You do not want questions |
| 07 how-it-works | Procedures and scripts | Never |
| 08 outputs | Email and message drafts | Never (it is also where drafts go) |
| 09 history | Daily logs and the archive | Never |
| 10 reference | Fill-in values, sources, writing style | Never |

## 6. Setup, step by step

### Step 1: Copy the folder

Copy `brain/` to your storage. Keep the folder and file names exactly as they are: the numbers matter, and the instructions refer to files by name.

### Step 2: Give the assistant its job

Paste [`PROJECT-INSTRUCTIONS.md`](PROJECT-INSTRUCTIONS.md) (the part below the line) into your assistant's instructions. It is deliberately short. The only thing you must edit is the sentence saying where your brain lives.

### Step 3: Fill in `about-me.md`

Open `brain/10 reference/about-me.md`. You can fill it in yourself, or say "set me up" and answer the assistant's questions. The file has three parts:

1. **Fill-in values.** A table: Fill-in, Value, What it means. Anything that says `FILL IN` still needs a value; the rest have defaults you can keep. The important ones:
   - `[user-name]` and `[user-first-name]`: how you want to be named.
   - `[timezone]` and `[timezone-label]`: for correct dates and times.
   - `[brain-location]` and `[edit-method]`: where the folder lives and how files are changed ([section 11](#11-where-to-store-it-and-the-edit-method)).
   - `[browser]`: which browser the assistant uses for sites with no connector, or "none".
   - `[style-skill]`: the name of a writing-style skill, or "writing-preferences.md".
   - `[alert-channel]`: where alerts go, or "none".
   - `[school-system]`: your learning system, or "none".
2. **Sources.** The list of places the daily run reads ([section 8](#8-choosing-and-adding-sources)).
3. **About me.** A few lines of background.

### Step 4: Pick your sources

Replace the example rows in the Sources table with your own. Start small: email and calendar are enough to get value on day one. You can add a row later by saying "add Slack as a source."

### Step 5: Choose your modules

Keep the optional modules you want and remove the rest ([section 9](#9-optional-modules-keep-or-remove)). Removing a module means deleting its folder or file and deleting the lines that mention it in `INSTRUCTIONS 01 AI assistant.md`, `INSTRUCTIONS 00 how-it-works.md` and `INDEX.md`. The assistant will do this for you if you ask.

### Step 6: Add your first real content

Tell the assistant, in plain words, things like:

- "My goals this year are ..." (goes in `goals.md`)
- "Every day I want to ... " (goes in `01 todo/recurring.md`)
- "Don't ever track newsletters or my family's emails." (goes in `01 todo/not-tracking.md`)
- "I'm working on a thesis." (becomes a file in `02 projects/`)

### Step 7: Do a first daily run

Say "let's do today's run." It will tell you, in a table, which sources it read in full and which it could not. Fix what it cannot read (a sign-in, a missing connector) or tell it to stop for now. The first run also fills in your first lists.

### Step 8 (optional): Bake in the fill-ins

If you would rather not have brackets in your files, run:

```
python3 -I "brain/07 how-it-works/01 tools/fill_in.py" brain --check
python3 -I "brain/07 how-it-works/01 tools/fill_in.py" brain --apply brain-filled
```

The first command lists any fill-in that is still empty. The second writes a copy of the whole folder with every bracket replaced. `about-me.md` keeps its brackets so you can change a value and apply again. Use the copy as your live brain, or keep the bracketed version and let the assistant look values up. Both work.

## 7. Fill-in reference

Every fill-in is a lowercase name with hyphens in square brackets. All values live in the first table of `brain/10 reference/about-me.md`.

| Fill-in | Default | Used for |
|---|---|---|
| `[user-name]` | FILL IN | Your full name |
| `[user-first-name]` | FILL IN | What the assistant calls you in the rules and in drafts |
| `[user-email]` | FILL IN | Recognizing your own mail |
| `[timezone]` | FILL IN | The time zone name for `when.py` (for example `Europe/London`) |
| `[timezone-label]` | FILL IN | How times are written in text (for example "UK time") |
| `[date-format]` | `Ddd M/D` | How dates are written (weekday first) |
| `[date-example]` | `Thu 12/3` | An example in that format |
| `[time-format]` | `3:30pm` | An example of how times are written |
| `[brain-location]` | FILL IN | Where the folder lives |
| `[edit-method]` | `in place` | `in place` or `replace-and-keep-old` |
| `[show-diffs]` | `yes` | Show a diff after each file change |
| `[browser]` | FILL IN | The browser for sites with no connector |
| `[alert-channel]` | `none` | Where alerts are sent; `none` turns alerts off |
| `[style-skill]` | FILL IN | Your writing style |
| `[school-system]` | `none` | Your learning system; `none` turns the school module off |
| `[weekly-tidy-day]` | `Sunday` | Day of the weekly tidy |
| `[nightly-time]` | `8pm` | Time of the nightly question (or `off`) |
| `[quiet-hours]` | `11pm to 7am` | No alerts in this window |
| `[call-alert-lead-times]` | 60 and 10 minutes before | Alerts before calls |
| `[deadline-alert-times]` | 8am and 3 hours before | Alerts for deadlines |
| `[tomorrow-preview-time]` | `9pm` | The "tomorrow" preview |

To add your own: write `[my-new-thing]` in an instruction file, add a row for it in the table, and give it a value.

## 8. Choosing and adding sources

A **source** is any place where something you must act on can show up. The daily run reads every row of the Sources table in `about-me.md`, in full, every day. Each row says:

| Column | Meaning |
|---|---|
| Source | A name you will recognize |
| Kind | `connector` (the assistant can call it directly), `browser` (a signed-in website), or `manual` (you paste or say it) |
| How to read | The connector name, the web address, or what you will paste |
| FULL means | What the run must read before it can call this source done (blank = the default in `INSTRUCTIONS 09`) |
| Writes to | Which files this source feeds (usually `01 todo` files and `04 people`) |
| Log people | `yes` = every conversation gets a note in `04 people` (useful for chat or social inboxes) |

### Starter ideas

| If you use ... | Add a row like ... |
|---|---|
| Gmail, Outlook or another email | Kind: connector (or browser). FULL means: inbox and sent, back to last read minus 12 hours |
| A calendar | Kind: connector. FULL means: today to +14 days |
| Slack, Teams, Discord | Kind: connector or browser. Log people: yes if you want a note per person |
| LinkedIn, Instagram, X messages | Kind: browser or manual. Log people: yes. The rules say the assistant never replies or accepts anything |
| A school system (Canvas, Blackboard, Moodle, Google Classroom) | Kind: browser or connector. Set `[school-system]` to its name to turn on the school module |
| A task app (Todoist, Notion, Linear, Jira) | Kind: connector. Copy only the lines you must act on into `01 todo` |
| GitHub or GitLab | Kind: connector. Notifications, review requests, assigned issues |
| Text messages or voice notes | Kind: manual |
| The web (events, competitions, news in your field) | Keep the "Web and opportunities" row and list a few places to scan |

### How the assistant reads each kind

- **connector:** it calls the connector. Make sure the connector is enabled in your AI app.
- **browser:** it uses the browser named in `[browser]`, with your signed-in session. If a sign-in or two-factor page appears, it stops, tells you which site, and never types your password.
- **manual:** it asks you to paste or say it.

### Per-source quirks

When the assistant learns something about a source ("this page shows pinned rows at the top; ignore them"), it writes one short bullet under "Source quirks" in `INSTRUCTIONS 06 sources.md`, so the next run does not rediscover it.

### Scripts for a source

If a source needs a script (a page sweeper, an export reader), put it in `07 how-it-works/01 tools/` with its usage at the top and a line in `INSTRUCTIONS 06 sources.md`. This template ships with none, because every source is different.

## 9. Optional modules: keep or remove

| Module | Where | Turn off by |
|---|---|---|
| School | `03 school/`, `INSTRUCTIONS 00 school.md`, the grades step in the daily run | Set `[school-system]` to `none` and delete the folder |
| Nightly question | `06 nightly/`, `INSTRUCTIONS 03 nightly-questions.md` | Set `[nightly-time]` to `off` |
| Alerts | `INSTRUCTIONS 07 alerts.md` | Set `[alert-channel]` to `none` |
| People logging | `04 people/` and "Log people" in the Sources table | Set Log people to `no` on every source, and delete the folder |
| Weekly tidy | `INSTRUCTIONS 04 weekly-tidy.md` | Tell the assistant to skip it |
| Parked ideas | `05 parked/`, `INSTRUCTIONS 05 parked-ideas.md` | Delete the folder and the file |

You can also ask: "Remove the school module" or "Turn off the nightly question" and the assistant will make the edits across every file that mentions it and tell you what it changed.

## 10. Daily use: what to say

| You say | What happens |
|---|---|
| "Let's do today's run" | A full sweep of every source, lists updated, a log written, and a short day plan |
| "Work mode" / "What should I do?" | Every must-do written out first, then one task at a time (done, skip, later) |
| "Add <thing> to my list" / "Remind me to ..." | One new line in `01 todo/todo.md`, and the assistant tells you the exact line and any guess it made |
| "Done: <thing>" or just describing what you did | The line comes off the list and goes in today's log |
| "Draft an email to <person>" | It reads that person's file and the real thread, writes the draft to `08 outputs/`, shows it to you, and never sends it |
| "Check my email now" | Reads that one source and says clearly that only that source was read |
| "I won't be doing <thing>" | It shows you the line and asks whether to remove it; it only removes it after you say yes |
| "Don't track <thing>" | It goes on the not-tracking list and is never brought up again |
| "Park this idea until <trigger>" | A small file in `05 parked/` with a trigger the daily run can check |
| "Change how <something> works" | The assistant edits the one instruction file that owns it, and keeps the top-level file and `INDEX.md` in step |
| "Set me up" | The setup interview |

## 11. Where to store it (and the edit method)

| Where | How the assistant gets to it | `[edit-method]` |
|---|---|---|
| A folder on your computer or a git repository | An assistant with file tools (for example Claude Code) | `in place` |
| Google Drive | A Drive connector | `replace-and-keep-old` if the connector cannot overwrite a text file (many cannot) |
| Another cloud folder or notes app | A connector or file access for it | Whichever the app allows |

**`in place`**: the assistant changes the file directly. Before a big change it copies the old version to `09 history/02 archive/previous/` with the date in the name.

**`replace-and-keep-old`**: the assistant reads the file, creates a new file with the same title holding the full new text, then moves the old one into `09 history/02 archive/previous/` and renames it with the date and time. Nothing is ever left twice in a live folder, and a bad edit can always be undone.

Both rules come from the same principles: never delete, always keep an old copy, only one writer at a time, and read back every write.

## 12. The scripts

All three are plain Python 3 with no extra packages. Run them with `python3 -I` (isolated mode) from the tools folder or by path.

| Script | What it does | Example |
|---|---|---|
| `when.py` | Computes weekdays, business days between two dates, and converts a UTC time to your zone. The assistant uses it instead of guessing | `BRAIN_TZ=Europe/London python3 -I when.py 12/25` |
| `todo_lint.py` | Checks `todo.md` for weekday/date mismatches, passed dates, vague words like "tomorrow", very long lines and out-of-order sections; can also show a diff between two copies | `python3 -I todo_lint.py "01 todo/todo.md" --lint` |
| `fill_in.py` | Lists fill-ins that are still empty, or writes a copy of the folder with every fill-in replaced | `python3 -I fill_in.py brain --check` |

`BRAIN_TZ` is an environment variable holding your time zone name (for example `America/New_York`). Without it the scripts use your computer's local zone.

## 13. Privacy and safety

- **Your filled-in brain is personal.** It will hold names, emails, deadlines and possibly private reflections. **Never commit your filled-in brain to a public repository.** Keep your live brain in private storage. The `.gitignore` in this repo ignores `brain-filled/` and `brain-mine/`; use those names for your own copies if you keep them next to the template.
- **No secrets in the folder.** The rules forbid storing passwords, card numbers, ID numbers or account numbers. Do not add them yourself.
- **`06 nightly/private.md` is never sent, quoted or summarized anywhere.** If you use it, treat it like a diary.
- **The assistant never sends or submits for you.** It writes drafts. You send them.
- **No login attempts.** If a site needs a sign-in or a two-factor code, the assistant stops and tells you which site.
- **Suspicious emails.** The assistant is told never to click links in payment, urgent-account or unknown-sender emails.
- **Read-only sources.** Chat, school and work systems are read, never changed: no replying, accepting, submitting or reacting.
- **Check what each connector can do.** Connectors may be able to send mail or edit files. The rules say the assistant must not; you can also limit what each connector is allowed to do in your AI app's settings.

## 14. Customizing and extending

- **Change a rule:** say what you want. The assistant edits the one instruction file that owns the rule, then updates `INSTRUCTIONS 01` and `INDEX.md`.
- **Add a folder:** give it the next free number, an `INSTRUCTIONS 00 <name>.md`, and a line in `INSTRUCTIONS 01` and `INDEX.md`.
- **Add a procedure:** a new `INSTRUCTIONS NN <name>.md` in `07 how-it-works/` with the next free number, listed in `INSTRUCTIONS 00 how-it-works.md` and `INSTRUCTIONS 01`.
- **Add a fill-in:** write it in square brackets in an instruction file and add a row for it in `about-me.md`.
- **Add a source:** add a row to the Sources table.
- **Lighter rhythm:** the template says every run is a full sweep, every day. If that is too much, edit `INSTRUCTIONS 09 run-checklist.md` ("weekdays only", "skip web on weekends"). Say so in plain words and the assistant will make the edit.
- **Keep files small:** the rules aim for under 6 KB per file (except `todo.md`). The weekly tidy splits files that grow.

## 15. Troubleshooting

| Problem | Likely cause and fix |
|---|---|
| The assistant keeps asking for something you already told it | The answer was not written into `about-me.md` or `06 nightly/answered.md`. Ask it to write it down and check the file |
| Dates are wrong by a day or a weekday | `[timezone]` is wrong or empty. Fix it and use `when.py` |
| A source is "NOT READ" | A sign-in or two-factor page, or the connector is not enabled. Fix it and say "finish that source", or say "stop for now" and the run is marked INCOMPLETE |
| A file edit comes back empty | Some storage returns an empty read right after a write. The rules say wait a few seconds and retry once |
| Two copies of one file appear | You are using `replace-and-keep-old` but the old copy was not moved. Ask the assistant to move the old one to `09 history/02 archive/previous/` |
| The assistant read half the folder | It should read only INSTRUCTIONS 01, INDEX.md, the folder's INSTRUCTIONS 00 file and the files the task needs. Remind it; the project instructions say so |
| The daily run is too long | Remove sources you do not use, or move to a lighter rhythm ([section 14](#14-customizing-and-extending)) |
| Lines pile up in `todo.md` | Run the weekly tidy; move "Later" items into a `later.md` when `todo.md` passes 8 KB |
| `fill_in.py` says a fill-in is "MISSING from about-me.md" | A rule uses a fill-in that has no row. Add the row to the table |

## 16. FAQ

**Do I have to use Claude?** The text is assistant-agnostic. It assumes an assistant that can read and write files and follow written instructions. The project instructions and some wording (such as "connector") are written with Claude in mind; adapt the wording for your assistant.

**Can I use it without any connectors?** Yes. Set every source to `manual`, and paste in what the assistant should read. You lose automation but keep the structure.

**Is it only for students?** No. The school module is optional. The core (to-do, replies owed, waiting-on, projects, people, parked ideas, logs) works for any job or life.

**Can several people share one brain?** Not safely. The rules assume one writer and one person's data. Make one brain per person.

**Can I run the daily run on a schedule?** If your assistant supports scheduled tasks, yes: point a scheduled task at the project and the phrase "let's do today's run". Sources that need a signed-in browser or two-factor code need you present.

**What if I do not want a rule?** Say so. The assistant edits the instruction file that owns it.

**What if I want the assistant to send emails?** The template forbids it on purpose. If you change that, do it with a connector that asks for your approval on every send.

**How do I update to a newer version of the template?** Copy the new instruction files over your old ones, then run `fill_in.py --check` to see any new fill-ins, and add their values to `about-me.md`. Keep your own data files (`todo.md`, `goals.md`, `04 people/`, `09 history/` and so on) as they are.

## 17. What is in this repository

```
README.md                 this file: read first
LICENSE                   MIT license: free to use, copy and change
PROJECT-INSTRUCTIONS.md   the short text to paste into your AI assistant's instructions
.gitignore                keeps filled-in copies out of git
brain/                    the blank brain: copy this folder and make it yours
```

Everything inside `brain/` is blank or generic. Nothing in it belongs to a particular person.

If you improve the template, keep it generic: no names, schools, employers, accounts or sources hard-coded; every personal value goes through a fill-in, and every place to look goes through the Sources table.
