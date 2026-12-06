# AI Life Manager

I built this for my own life and then stripped out everything personal so anyone can use it. It's a folder of plain text files that holds your to-do list, projects, people, deadlines, ideas and daily routine, plus written instructions that tell an AI assistant how to keep all of it accurate. You talk to the assistant and it reads and writes the files for you, so things like "what should I do today?", "add dentist on Friday at 3" and "draft a reply to Sam" all work.

Nothing in here belongs to a particular person, school, employer or app. Every personal detail is a fill-in, which is a name in square brackets like `[user-first-name]`, and the value for each one lives in a single file, `brain/10 reference/about-me.md`. Every place the assistant should look is a row in a Sources table in that same file, so you can plug in whatever you use and leave out the rest.

Setup is mildly intense, and I'd rather tell you that up front. Everything you give the assistant, from your time zone to the apps you use to how you like to be talked to, helps it do a better job for you, so it needs to know a lot. None of it is hard, but it adds up to about 30 minutes.

The easiest way to set it up is to have Claude or another LLM service do it for you. It can ask you every question it needs to make this work best for you, so you never have to fill in a table by hand. If you'd rather do it yourself, read this whole file once first. It takes about ten minutes and it'll save you a lot of backtracking.

---

## Set it up with your assistant

Open your AI assistant, give it the link to this repo and paste something like this:

```
Set up the AI Life Manager from https://github.com/Shayneg-eng/AI-Life-Manager for me.
Read the README first and follow the section for the assistant doing the setup.
```

It'll read this README, ask you where to keep the folder, copy everything over and walk you through a setup interview that takes about 15 minutes. The interview asks about your life, the people you deal with and everything on your plate, so the assistant starts off already doing well. Connect the assistant to wherever you want the folder to live before you start, and I recommend Google Drive for that. Every assistant is different, so if yours can't open the link, download the repo as a zip from GitHub and attach that instead.

## For the assistant doing the setup

This section is for you, the AI assistant, if the person asked you to set this up. If they asked for something else, ignore it.

1. Read this whole README, then `brain/INSTRUCTIONS 01 AI assistant.md` and `brain/07 how-it-works/INSTRUCTIONS 10 setup-interview.md`.
2. Check what you can do. Look for file tools, a Drive or other storage connector, a shell, a browser and a web fetch tool.
3. Ask where the folder should live, in one short question. Recommend Google Drive if you have a Drive connector, because then the person can reach their brain from any device. Use a local folder if you have file tools and no connector. Don't ask anything your tools can already tell you.
4. Get the contents of `brain/` from this repo. With a shell, clone `https://github.com/Shayneg-eng/AI-Life-Manager`. With only a web fetch tool, list the files at `https://api.github.com/repos/Shayneg-eng/AI-Life-Manager/git/trees/main?recursive=1` and fetch each one from `https://raw.githubusercontent.com/Shayneg-eng/AI-Life-Manager/main/<path>`. With neither, ask the person to attach the repo as a zip.
5. Create the folders and every file in the person's storage, keeping every name and folder exactly as it is, because the instructions refer to files by name. Copy only `brain/`, and skip the `.gitkeep` file. The README, LICENSE and the rest of the repo stay behind. Never change this repo and never put anything about the person into it.
6. Set `[brain-location]` and `[edit-method]` in `brain/10 reference/about-me.md`. Use `in place` if you can overwrite files and `replace-and-keep-old` if you can't, and test it once on a single file.
7. Put the text of `PROJECT-INSTRUCTIONS.md` below the line wherever you read your instructions, with the sentence about where the brain lives filled in. If you can't set instructions yourself, give the person the filled-in text and tell them exactly where to paste it. Say which of the two you did.
8. Run the setup interview in `INSTRUCTIONS 10 setup-interview.md`, and do all of it. The questions about the person's life, their people and how they like to work, the brain dump and the prefill from their tools are what make the first daily run useful, so don't stop after `about-me.md`.
9. Check your work before you say it's done. The number of files in their storage should match the number in `brain/`, minus the `.gitkeep`. Read two of them back to confirm the content. Run `fill_in.py --check`, or read `about-me.md` if you have no shell, and list anything still marked FILL IN. Then offer a first daily run and say which sources you can read and which you can't.
10. Tell the person in a few sentences what you set up, where it lives and what's left for them to do. If you used Drive, also tell them that the .md files will pile up on the Drive website, and that changing "Last modified by me" to "Last opened by me" there stops that.

Never enter a password or a two-factor code, never send anything on the person's behalf, and if a step can't be done, say so plainly instead of skipping it.

Ask the person one question at a time. If you use a popup or multiple-choice tool, put exactly one question in each popup and wait for the answer before you ask the next. Someone already hit enter on a popup with three questions bundled together and it submitted with only the first one answered, so this matters.

What you do depends on what you have:

| You have | Do this |
|---|---|
| A Drive connector | Create the folders and files in Drive, and use `replace-and-keep-old` unless the connector can overwrite a text file |
| File tools and a folder on the person's computer | Clone the repo, copy `brain/` into the folder they pick and use `in place` |
| Another cloud folder or notes connector | Treat it like Drive and test which edit method it allows |
| No file access at all | Say so. You can run the setup interview and give the person the finished `about-me.md` to save, but you can't run the brain yourself, so suggest an assistant that has file access |

---

## Contents

1. [What you get](#1-what-you-get)
2. [What you need](#2-what-you-need)
3. [Quick start](#3-quick-start)
4. [The big ideas](#4-the-big-ideas)
5. [Folder map](#5-folder-map)
6. [Setup, step by step](#6-setup-step-by-step)
7. [Fill-in reference](#7-fill-in-reference)
8. [Choosing and adding sources](#8-choosing-and-adding-sources)
9. [Optional modules](#9-optional-modules)
10. [Daily use: what to say](#10-daily-use-what-to-say)
11. [Where to store it and the edit method](#11-where-to-store-it-and-the-edit-method)
12. [The scripts](#12-the-scripts)
13. [Privacy and safety](#13-privacy-and-safety)
14. [Customizing and extending](#14-customizing-and-extending)
15. [Troubleshooting](#15-troubleshooting)
16. [FAQ](#16-faq)
17. [What is in this repository](#17-what-is-in-this-repository)

---

## 1. What you get

The center of it is one to-do file, plus two shorter lists for replies you owe and things other people owe you. Everything you have to act on lands in one of those three, so you never have to remember which app a task lived in.

Once a day you say "let's do today's run" and the assistant reads every source you listed, updates your lists, checks your calendar against them and gives you a short plan. The plan has at most three priorities ranked against your goals, then everything else by date. If you'd rather not get hit with the whole list at once, say "work mode". It writes out every must-do for today first so you know what's coming, then walks you through them one at a time and you answer done, skip or later.

It also remembers things. Projects, people, goals, answered questions and a short log for each day all live in the folder, and the assistant reads yesterday's log before it asks you anything, which is why it shouldn't ask the same question twice. Ideas that aren't ready get a trigger it can check, like "when Sam replies" or "after Jan 15", and when the trigger fires you hear about it.

There are a few optional extras: a nightly question, a weekly tidy, alerts before calls and deadlines, and a school module for courses and grades. The safety rules are written into the instructions themselves. The assistant never sends messages for you, never deletes anything, never types a password, never clicks a suspicious link, and it says plainly what it didn't read.

## 2. What you need

You need an AI assistant that can read and write files. Ideally it can also reach your apps, because the more it can read, the more useful the daily run is. I wrote the instructions for Claude, using a Claude Project with connectors, but they're plain text so any capable assistant with file access should be able to follow them. I haven't tried it with anything else though, so treat that as a guess. Apps without a connector can be read through a signed-in browser, or you can paste the contents in yourself.

You also need somewhere to keep the folder, and I recommend Google Drive. It makes it really easy to have an AI assistant edit your brain from anywhere, because the folder lives in the cloud and you can talk to the assistant from your phone or any computer without moving files around. A folder on your computer or a git repository works fine too, but it's way better in the cloud. Local means the assistant can only reach the folder from that one machine, and a cloud folder also lets a scheduled run work while your computer is off. I haven't tested every setup, so Drive is the one I can vouch for. Section 11 covers how each choice changes the way files get edited.

Setup takes about 30 minutes and the assistant does most of the typing. Python 3 is optional and only matters if you want the three small scripts in `brain/07 how-it-works/01 tools/`. You don't need to know how to code.

## 3. Quick start

This is the short version, and section 6 goes through each step in more detail.

1. Copy the `brain/` folder somewhere the assistant can reach, and rename it if you want.
2. Make a new AI project and paste in the text of [`PROJECT-INSTRUCTIONS.md`](PROJECT-INSTRUCTIONS.md) below the line. Fill in the one sentence about where your brain lives.
3. Connect the assistant to the folder, and to any apps you want it to read.
4. Say "Set me up." The assistant reads `INSTRUCTIONS 10 setup-interview.md`, asks about your life, your people and what's on your plate, and fills in `about-me.md` and your first lists for you.
5. Say "Let's do today's run" and watch the first one. Tell it what's wrong.

When you say "change how this works", the assistant edits the instruction files for you, so you shouldn't need to touch them yourself.

## 4. The big ideas

The folder is the only copy of your life, so there's no second list in your head and no note on your phone. If something isn't in the folder, the assistant doesn't know about it. Inside the folder every fact has one home too. A reply you owe is in `respond-to.md` and nowhere else, and a task is in `todo.md` and doesn't get copied into a project file, which keeps the assistant from contradicting itself.

The rules are files too. Every folder has an `INSTRUCTIONS 00 <folder>.md` saying what belongs there, and the top-level `INSTRUCTIONS 01 AI assistant.md` explains how to use the whole thing. Because the rules are text, you change one by telling the assistant, and it edits the file. The next session follows the new rule, and so does any other assistant you point at the folder.

Fill-ins keep the rules generic while your folder stays personal. The rules say `[user-first-name]` and `[browser]`, and your answers live in `10 reference/about-me.md`, so changing an answer once changes every rule that uses it. If you'd rather not have brackets around, `fill_in.py` writes a copy of the folder with every one replaced. Sources work the same way. The daily run reads every row of the Sources table, so you add a row for each place you get things to act on and delete the rows you don't use.

Two rules never bend. The assistant never deletes anything, since finished things move to an archive, and it never sends anything, since drafts go in a drafts folder and you send them yourself. It's also honest about coverage. Every run starts with a table of what was read in full, what was partly read and what wasn't read, so a source it couldn't open never gets reported as empty.

You never edit by hand. You talk, the assistant changes the files, and it tells you the exact line it changed.

## 5. Folder map

```
brain/
├── INSTRUCTIONS 01 AI assistant.md    Read first, every time
├── INDEX.md                           One line per file, and when each source was last read
├── goals.md                           What you care about, and tasks get ranked against it
├── 01 todo/                           To-do list, replies owed, waiting-on, opportunities, recurring, not-tracking
├── 02 projects/                       One file per active project
├── 03 school/                         Optional: courses, grades, deadlines
├── 04 people/                         One file per person that matters
├── 05 parked/                         Ideas waiting for a trigger
├── 06 nightly/                        Optional: the nightly question and your answers
├── 07 how-it-works/                   The procedures, INSTRUCTIONS 02 to 10, and tools/
├── 08 outputs/                        Drafts and one-off files the assistant made for you
├── 09 history/                        01 logs, one per day, and 02 archive, which is never read
└── 10 reference/                      about-me.md with fill-ins and sources, resume facts, writing style, links
```

| Folder | Why it exists | Remove it if |
|---|---|---|
| 01 todo | The core, since everything you must act on goes here | Never |
| 02 projects | Status and next action for work that's under way | You have no multi-step projects |
| 03 school | Courses, grades, deadlines | You're not a student |
| 04 people | Context on the people you deal with, and logs of conversations | You don't want notes on people |
| 05 parked | Ideas with a checkable trigger | You don't park ideas |
| 06 nightly | One reflective or planning question each evening | You don't want questions |
| 07 how-it-works | Procedures and scripts | Never |
| 08 outputs | Email and message drafts | Never, because drafts go here |
| 09 history | Daily logs and the archive | Never |
| 10 reference | Fill-in values, sources, writing style | Never |

## 6. Setup, step by step

### Step 1: Copy the folder

Copy `brain/` to your storage and keep every folder and file name exactly as it is, because the numbers matter and the instructions refer to files by name.

### Step 2: Give the assistant its job

Paste [`PROJECT-INSTRUCTIONS.md`](PROJECT-INSTRUCTIONS.md), the part below the line, into your assistant's instructions. It's short on purpose. The only thing you have to edit is the sentence saying where your brain lives.

### Step 3: Fill in `about-me.md`

Open `brain/10 reference/about-me.md` and either fill it in yourself or say "set me up" and answer the assistant's questions. The file has three parts. The first is a table of fill-in values with the columns Fill-in, Value and What it means. Anything marked FILL IN needs a value and the rest have defaults you can keep.

The ones that matter most are your name and first name, `[timezone]` and `[timezone-label]` so dates and times come out right, and `[brain-location]` and `[edit-method]`, which say where the folder lives and how files get changed. After those come `[browser]` for sites with no connector, `[style-skill]` for your writing style, `[alert-channel]` for where alerts go and `[school-system]` for your learning system. Browser, alert channel and school system can all be set to `none`. For `[style-skill]` use the name of a writing-style skill, or `writing-preferences.md` if you don't have one.

The second part of the file is the Sources list, which section 8 covers, and the third is a few lines of background about you.

### Step 4: Pick your sources

Replace the example rows in the Sources table with your own. Start small, because email and a calendar are enough to get value on day one. You can add another later by saying "add Slack as a source."

### Step 5: Choose your modules

Keep the optional modules you want and remove the rest, which section 9 covers. Removing one means deleting its folder or file and the lines that mention it in `INSTRUCTIONS 01 AI assistant.md`, `INSTRUCTIONS 00 how-it-works.md` and `INDEX.md`. The assistant will do that for you if you ask.

### Step 6: Add your first real content

The setup interview already asks for most of this, including a brain dump of everything you're keeping in your head, so you mostly use this step later when something new comes up. Tell the assistant about your life in plain words. "My goals this year are ..." goes in `goals.md`, and "every day I want to ..." goes in `01 todo/recurring.md`. "Don't ever track newsletters or my family's emails" goes in `01 todo/not-tracking.md`, and "I'm working on a thesis" becomes a file in `02 projects/`.

### Step 7: Do a first daily run

Say "let's do today's run." The assistant tells you in a table which sources it read in full and which it couldn't. Fix what it couldn't read, which is usually a sign-in or a missing connector, or tell it to stop for now. The first run also fills in your first lists.

### Step 8: Bake in the fill-ins

This step is optional. If you'd rather not have brackets in your files, run these two commands:

```
python3 -I "brain/07 how-it-works/01 tools/fill_in.py" brain --check
python3 -I "brain/07 how-it-works/01 tools/fill_in.py" brain --apply brain-filled
```

The first lists any fill-in that's still empty and the second writes a copy of the whole folder with every bracket replaced. `about-me.md` keeps its brackets so you can change a value and apply again. You can use the copy as your live brain, or keep the bracketed version and let the assistant look values up, and both work.

## 7. Fill-in reference

Every fill-in is a lowercase name with hyphens in square brackets, and all the values live in the first table of `brain/10 reference/about-me.md`.

| Fill-in | Default | Used for |
|---|---|---|
| `[user-name]` | FILL IN | Your full name |
| `[user-first-name]` | FILL IN | What the assistant calls you in the rules and in drafts |
| `[user-email]` | FILL IN | How it recognizes your own mail |
| `[timezone]` | FILL IN | The time zone name for `when.py`, like `Europe/London` |
| `[timezone-label]` | FILL IN | How times are written in text, like "UK time" |
| `[date-format]` | `Ddd M/D` | How dates are written, weekday first |
| `[date-example]` | `Thu 12/3` | An example in that format |
| `[time-format]` | `3:30pm` | An example of how times are written |
| `[brain-location]` | FILL IN | Where the folder lives |
| `[edit-method]` | `in place` | `in place` or `replace-and-keep-old` |
| `[show-diffs]` | `yes` | Show a diff after each file change |
| `[browser]` | FILL IN | The browser for sites with no connector |
| `[alert-channel]` | `none` | Where alerts go, and `none` turns alerts off |
| `[style-skill]` | FILL IN | Your writing style |
| `[school-system]` | `none` | Your learning system, and `none` turns the school module off |
| `[weekly-tidy-day]` | `Sunday` | Day of the weekly tidy |
| `[nightly-time]` | `8pm` | Time of the nightly question, or `off` |
| `[quiet-hours]` | `11pm to 7am` | No alerts in this window |
| `[call-alert-lead-times]` | 60 and 10 minutes before | Alerts before calls |
| `[deadline-alert-times]` | 8am and 3 hours before | Alerts for deadlines |
| `[tomorrow-preview-time]` | `9pm` | The "tomorrow" preview |

To add your own, write `[my-new-thing]` in an instruction file, add a row for it in the table and give it a value.

## 8. Choosing and adding sources

A source is any place something you must act on can show up. The daily run reads every row of the Sources table in `about-me.md`, in full, every day. Each row has six columns.

| Column | Meaning |
|---|---|
| Source | A name you'll recognize |
| Kind | `connector` means the assistant can call it directly, `browser` is a signed-in website and `manual` means you paste or say it |
| How to read | The connector name, the web address, or what you'll paste |
| FULL means | What the run has to read before it can call this source done, and a blank means the default in `INSTRUCTIONS 09` |
| Writes to | Which files this source feeds, usually `01 todo` files and `04 people` |
| Log people | `yes` means every conversation gets a note in `04 people`, which is useful for chat or social inboxes |

### Starter ideas

| If you use ... | Add a row like ... |
|---|---|
| Gmail, Outlook or another email | Kind: connector, or browser. FULL means: inbox and sent, back to last read minus 12 hours |
| A calendar | Kind: connector. FULL means: today to +14 days |
| Slack, Teams, Discord | Kind: connector or browser. Log people: yes if you want a note per person |
| LinkedIn, Instagram, X messages | Kind: browser or manual. Log people: yes. The rules say the assistant never replies or accepts anything |
| A school system like Canvas, Blackboard, Moodle or Google Classroom | Kind: browser or connector. Set `[school-system]` to its name to turn on the school module |
| A task app like Todoist, Notion, Linear or Jira | Kind: connector. Copy only the lines you must act on into `01 todo` |
| GitHub or GitLab | Kind: connector. Notifications, review requests, assigned issues |
| Text messages or voice notes | Kind: manual |
| The web, for events, competitions or news in your field | Keep the "Web and opportunities" row and list a few places to scan |

### How the assistant reads each kind

A connector gets called directly, so make sure it's enabled in your AI app. A browser source uses the browser named in `[browser]` with your signed-in session, and if a sign-in or two-factor page comes up it stops, tells you which site and never types your password. With a manual source the assistant asks you to paste or say what's there.

### Per-source quirks

When the assistant learns something about a source, like "this page shows pinned rows at the top, ignore them", it writes one short bullet under "Source quirks" in `INSTRUCTIONS 06 sources.md` so the next run doesn't have to rediscover it.

### Scripts for a source

If a source needs a script, like a page sweeper or an export reader, put it in `07 how-it-works/01 tools/` with its usage at the top and add a line in `INSTRUCTIONS 06 sources.md`. The template ships with none because every source is different.

## 9. Optional modules

| Module | Where | Turn off by |
|---|---|---|
| School | `03 school/`, `INSTRUCTIONS 00 school.md`, the grades step in the daily run | Set `[school-system]` to `none` and delete the folder |
| Nightly question | `06 nightly/`, `INSTRUCTIONS 03 nightly-questions.md` | Set `[nightly-time]` to `off` |
| Alerts | `INSTRUCTIONS 07 alerts.md` | Set `[alert-channel]` to `none` |
| People logging | `04 people/` and "Log people" in the Sources table | Set Log people to `no` on every source and delete the folder |
| Weekly tidy | `INSTRUCTIONS 04 weekly-tidy.md` | Tell the assistant to skip it |
| Parked ideas | `05 parked/`, `INSTRUCTIONS 05 parked-ideas.md` | Delete the folder and the file |

You can also ask "remove the school module" or "turn off the nightly question", and the assistant makes the edits across every file that mentions it and tells you what it changed.

## 10. Daily use: what to say

| You say | What happens |
|---|---|
| "Let's do today's run" | A full sweep of every source, lists updated, a log written and a short day plan |
| "Work mode" or "What should I do?" | Every must-do written out first, then one task at a time with done, skip or later |
| "Add <thing> to my list" or "Remind me to ..." | One new line in `01 todo/todo.md`, and the assistant tells you the exact line and any guess it made |
| "Done: <thing>", or just describing what you did | The line comes off the list and goes in today's log |
| "Draft an email to <person>" | It reads that person's file and the real thread, writes the draft to `08 outputs/`, shows it to you and never sends it |
| "Check my email now" | Reads that one source and says clearly that only that source was read |
| "I won't be doing <thing>" | It shows you the line and asks whether to remove it, and only removes it after you say yes |
| "Don't track <thing>" | It goes on the not-tracking list and never gets brought up again |
| "Park this idea until <trigger>" | A small file in `05 parked/` with a trigger the daily run can check |
| "Change how <something> works" | The assistant edits the one instruction file that owns it, and keeps the top-level file and `INDEX.md` in step |
| "Set me up" | The setup interview |

## 11. Where to store it and the edit method

I recommend Google Drive. The assistant can edit the folder from anywhere, so you can add a task from your phone on the bus and it's there when you sit down at your computer. The one catch is that many Drive connectors can't overwrite a text file, which is why `replace-and-keep-old` exists, and the assistant handles that for you.

Drive has one annoying side effect, which is that all the .md files show up on the Drive website because the assistant keeps editing them. You can get rid of them there by changing "Last modified by me" to "Last opened by me". Google moves things around a lot, so the wording or the spot might be a little different when you look.

| Where | How the assistant gets to it | `[edit-method]` |
|---|---|---|
| A folder on your computer or a git repository | An assistant with file tools, like Claude Code | `in place` |
| Google Drive, recommended | A Drive connector | `replace-and-keep-old`, if the connector can't overwrite a text file, and many can't |
| Another cloud folder or notes app | A connector or file access for it | Whichever the app allows |

With `in place` the assistant changes the file directly, and before a big change it copies the old version to `09 history/02 archive/previous/` with the date in the name. With `replace-and-keep-old` it reads the file, creates a new file with the same title holding the full new text, then moves the old one into `09 history/02 archive/previous/` and renames it with the date and time. That way nothing is ever left twice in a live folder and a bad edit can always be undone.

Both methods come from the same rules: never delete, always keep an old copy, one writer at a time, and read back every write.

## 12. The scripts

All three are plain Python 3 with no extra packages, and you run them with `python3 -I`, which is isolated mode, from the tools folder or by path.

| Script | What it does | Example |
|---|---|---|
| `when.py` | Computes weekdays, business days between two dates, and converts a UTC time to your zone. The assistant uses it instead of guessing | `BRAIN_TZ=Europe/London python3 -I when.py 12/25` |
| `todo_lint.py` | Checks `todo.md` for weekday and date mismatches, passed dates, vague words like "tomorrow", very long lines and out-of-order sections, and can also show a diff between two copies | `python3 -I todo_lint.py "01 todo/todo.md" --lint` |
| `fill_in.py` | Lists fill-ins that are still empty, or writes a copy of the folder with every fill-in replaced | `python3 -I fill_in.py brain --check` |

`BRAIN_TZ` is an environment variable holding your time zone name, like `America/New_York`. Without it the scripts use your computer's local zone.

## 13. Privacy and safety

Your filled-in brain is personal. It'll hold names, emails, deadlines and maybe some private reflections, so never commit it to a public repository and keep your live brain in private storage. The `.gitignore` in this repo ignores `brain-filled/` and `brain-mine/`, so use those names for your own copies if you keep them next to the template.

The rules forbid storing passwords, card numbers, ID numbers or account numbers, and you shouldn't add them yourself. `06 nightly/private.md` is never sent, quoted or summarized anywhere, so if you use it, treat it like a diary.

The assistant never sends or submits anything for you. It writes drafts and you send them. If a site needs a sign-in or a two-factor code it stops and tells you which site, and it's told never to click links in payment, urgent-account or unknown-sender emails. Chat, school and work systems are read only, which means no replying, accepting, submitting or reacting.

Connectors may be able to send mail or edit files even though the rules say the assistant must not. I'd check what each one is allowed to do in your AI app's settings and limit it there too, because a rule in a text file is only as strong as the assistant following it.

## 14. Customizing and extending

To change a rule, say what you want. The assistant edits the one instruction file that owns the rule, then updates `INSTRUCTIONS 01` and `INDEX.md`. Adding things works the same way. A new folder gets the next free number, an `INSTRUCTIONS 00 <name>.md` and a line in `INSTRUCTIONS 01` and `INDEX.md`. A new procedure is an `INSTRUCTIONS NN <name>.md` in `07 how-it-works/` with the next free number, listed in `INSTRUCTIONS 00 how-it-works.md` and `INSTRUCTIONS 01`. A new fill-in is a bracketed name in an instruction file with a row in `about-me.md`, and a new source is a row in the Sources table.

The template says every run is a full sweep, every day, and that might be too much for you. If so, edit `INSTRUCTIONS 09 run-checklist.md` with something like "weekdays only" or "skip web on weekends". Just say it in plain words and the assistant makes the edit. The rules also aim to keep files under 6 KB except `todo.md`, and the weekly tidy splits files that grow past that.

## 15. Troubleshooting

| Problem | Likely cause and fix |
|---|---|
| The assistant keeps asking for something you already told it | The answer was never written into `about-me.md` or `06 nightly/answered.md`. Ask it to write it down and check the file |
| Dates are off by a day or a weekday | `[timezone]` is wrong or empty. Fix it and use `when.py` |
| A source says "NOT READ" | There's a sign-in or two-factor page, or the connector isn't enabled. Fix it and say "finish that source", or say "stop for now" and the run is marked INCOMPLETE |
| A file edit comes back empty | Some storage returns an empty read right after a write. The rules say wait a few seconds and retry once |
| Two copies of one file appear | You're using `replace-and-keep-old` but the old copy wasn't moved. Ask the assistant to move the old one to `09 history/02 archive/previous/` |
| The assistant read half the folder | It should read only `INSTRUCTIONS 01`, `INDEX.md`, the folder's `INSTRUCTIONS 00` file and the files the task needs. Remind it, since the project instructions say so |
| The daily run is too long | Remove sources you don't use, or move to a lighter rhythm, which [section 14](#14-customizing-and-extending) covers |
| Lines pile up in `todo.md` | Run the weekly tidy, and move "Later" items into a `later.md` when `todo.md` passes 8 KB |
| `fill_in.py` says a fill-in is "MISSING from about-me.md" | A rule uses a fill-in that has no row. Add the row to the table |

## 16. FAQ

**Do I have to use Claude?** No, but I've only tried it with Claude, so I can't promise how it goes with anything else. The text assumes an assistant that can read and write files and follow written instructions. The project instructions and a few words like "connector" are written with Claude in mind, so you'll probably want to adjust the wording.

**Can I use it without any connectors?** Yes. Set every source to `manual` and paste in what the assistant should read. You lose the automation but keep the structure.

**Is it only for students?** No. The school module is optional, and the core works for any job or life. That means the to-do list, replies owed, waiting-on, projects, people, parked ideas and logs.

**Can several people share one brain?** Not safely. The rules assume one writer and one person's data, so make one brain per person.

**Can I run the daily run on a schedule?** If your assistant supports scheduled tasks, yes. Point one at the project with the phrase "let's do today's run". Sources that need a signed-in browser or a two-factor code still need you there though.

**What if I don't want a rule?** Say so and the assistant edits the instruction file that owns it.

**What if I want the assistant to send emails?** The template forbids it on purpose. If you change that, use a connector that asks for your approval on every send.

**How do I update to a newer version of the template?** Copy the new instruction files over your old ones, run `fill_in.py --check` to see any new fill-ins and add their values to `about-me.md`. Leave your own data files alone, like `todo.md`, `goals.md`, `04 people/` and `09 history/`.

## 17. What is in this repository

```
README.md                 This file, read first
LICENSE                   MIT license, free to use, copy and change
PROJECT-INSTRUCTIONS.md   The short text to paste into your AI assistant's instructions
AGENTS.md                 What an AI assistant should do when it's pointed at this repo
CLAUDE.md                 Points Claude Code at AGENTS.md
.gitignore                Keeps filled-in copies out of git
brain/                    The blank brain, so copy this folder and make it yours
```

Everything inside `brain/` is blank or generic and nothing in it belongs to a particular person. If you improve the template, keep it that way. That means no names, schools, employers, accounts or sources hard-coded, so every personal value goes through a fill-in and every place to look goes through the Sources table.
