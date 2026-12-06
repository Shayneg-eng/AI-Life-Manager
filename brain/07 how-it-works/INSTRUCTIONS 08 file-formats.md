# File formats

Templates for every kind of file. Keep files under about 6 KB. Dates are written in the format [date-format] (example: [date-example]).

## 01 todo / todo.md

Sections, in this order: Today and soon, This week, Later, School (optional; one sub-heading per class, for homework, exams and class events), Personal and fun, Other (anything that fits nowhere else). A line:

`- [ ] Thu 12/3, 10:30am: what, with who, where (why or source, added Wed 12/2)`

Optional ending for a task [user-first-name] keeps avoiding: `Friction: low/medium/high. Micro-step: a 10-15 minute first step.` High means untouched for more than 48 hours or a recurring blocker. Remove the ending when the task is done or dropped.

Done lines are moved to the day's log the same day. Every line must stand on its own.

## 01 todo / recurring.md

One line per repeating item with its schedule: `- Every day: Stretch`, `- Every Monday, 7:45-8:45pm: Club meeting`. The daily run turns these into the day's list.

## 01 todo / respond-to.md

Everything [user-first-name] owes someone a reply to (email, text, chat apps). One line each:

`- [ ] Who (source or contact): what they asked, asked Mon 11/23, deadline if any, draft in 08 outputs if started`

The daily run adds a line when a new message needs a reply and removes it (sent-mail check) once they have answered. Oldest first. A line they answer moves to waiting-on.md if they now expect something back.

## 01 todo / waiting-on.md

Everything other people owe [user-first-name]:

`- Who (contact): what they owe, since Mon 11/23, last nudge Thu 12/3, ball with them`

The daily run decides per line whether a nudge would help now (no fixed number of days).

## 01 todo / opportunities.md

First line: `Scanned <date>: N new, M expired`. Then one line each:

`- Name: what it is, who it is for, deadline Fri 1/31, link or source`

## 01 todo / not-tracking.md

Sections: Never track (kinds of mail and senders), Declined (events and items they said no to, with the date), People not tracked, Closed (finished or dropped matters). One line each: `- What or who: reason in their words, date`.

## 02 projects / <name>.md

```
# <Project name>
Status: one line
Next action: one concrete step, with a date if there is one
Last touched: Wed 12/2
Why it matters: their words, if they said them
People: names (link to 04 people files)
Open items: short list
Notes: dated lines, newest first
```

## 04 people / First_Last.md and index.md

```
# Name
Role: who they are to [user-first-name]
Contact: email or phone, only what was shared
Last contact: Wed 12/2, how
Dates: birthday or follow-up dates if known
Status: what is going on with them
Notes: dated lines, newest first (label guesses "(inferred)")
```

index.md: one line per person, `Name: file name, role`.

## 05 parked / <idea>.md

```
# Idea
Parked: Wed 12/2
Idea: one or two sentences
Why it matters: their words
Trigger: one checkable trigger (see INSTRUCTIONS 05 parked-ideas.md)
When it fires: the suggested next step
```

## 03 school /

course-map.md: each course with id, weights, dates the school system will not show, quirks. grades.md: latest grades and score history. deadlines.md: exam dates, due dates not in the system.

## 06 nightly /

tonight.md: the date and tonight's question. answered.md: date, question, answer in short, what changed. private.md: reflections, never sent.

## 09 history / 01 logs / YYYY-MM-DD.md

```
# Wed 12/2
Source table: source, status (FULL, PARTIAL or NOT READ), what changed
Summary: 2-4 lines of what happened
Carry-over: what is open, what was answered, what is pending
```

Under 3 KB.

## 08 outputs /

Email drafts: `lastname_topic.md`. They stay after sending.

## 10 reference /

Facts that rarely change, one topic per file, so only the needed one is read. about-me.md also holds the fill-in values and the list of sources. Never store passwords, card or ID numbers. Update a file when [user-first-name] says a fact changed, and date the line.
