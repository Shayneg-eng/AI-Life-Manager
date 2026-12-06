# Setup interview (first time, and when something big changes)

Fills in 10 reference / about-me.md and then tailors and seeds the rest of the brain by asking [user-first-name] questions, so the first daily run starts from a real picture of their life and not a blank folder. Run it when INDEX.md says "Set up on: not yet", when they say "set me up", or when a big change happens (new school year, new job, new tools). It takes about 15 minutes.

## How to run it

1. Read INSTRUCTIONS 01 AI assistant.md and about-me.md. Skip any row or file that is already filled in.
2. Say in one sentence what is starting, that it takes about 15 minutes, and that they can skip any question.
3. Ask one question at a time. If the interface has a popup or multiple-choice question tool, use it with exactly one question per popup, wait for the answer, and only then ask the next, because bundled questions are easy to submit by accident with only the first one answered (people can always type their own answer). Never ask what a connected tool can tell you (the time zone from the calendar, the email address from the email connector). Look it up and confirm in one line.
4. Write each answer into the right file right away, in their words, changing only that row or line. Date what you add.
5. Do not guess. If they skip a question, leave "FILL IN" or "(nothing yet)" and move on. Anything you work out yourself is marked "(inferred)" so they can veto it.
6. Never store passwords, card numbers, ID numbers or account numbers. If they offer one, say it does not go in the folder.

## The topics

Work through these one topic at a time, and ask each topic's questions one by one.

1. Who: name, first name or what to call them, what they do (student, working, both, other), time zone.
2. Where things live and how edits work: where this folder is stored, edit method, whether they want diffs shown after each change.
3. How the assistant talks and writes: browser to use for signed-in sites, alert channel (or none), writing style (a skill name or a short description; offer to build writing-preferences.md from three samples of their writing).
4. Sources: ask "where do things you must act on show up?" Offer the examples table in about-me.md (email, calendar, chat apps, school or work systems, task apps, social inboxes, the web). For each one they pick: connector, browser or manual; which items count; whether to log people; what FULL means. Check which connectors are actually available before promising one.
5. Rhythm: which day for the weekly tidy, whether to use nightly questions and at what time, quiet hours, alert lead times (only if an alert channel is set).
6. Modules: keep or remove 03 school, nightly questions, alerts, people logging. Removing means deleting the folder or file and editing INSTRUCTIONS 01, INSTRUCTIONS 00 how-it-works and INDEX.md in the same turn.

## The tailoring topics

These make the first run good. Ask them after the topics above.

7. Their life right now: what they are working toward this season, what takes most of their week, and what they keep forgetting or avoiding. Write the answers to "About me" in about-me.md, and write the goals (this year, this season, longer term) to goals.md. Note the avoided things as friction, so the daily run offers a small first step for them.
8. How to work with them: how blunt or gentle to be, how hard to push on late items, how long answers should be, how many priorities they want in a day plan, and when their day starts and ends. Write these to "About me" in about-me.md. Anything about how drafts should sound goes to writing-preferences.md.
9. Things never to do or bring up: topics, people, senders and kinds of mail to leave alone. Write them to 01 todo / not-tracking.md, and to goals.md only if it is about what they want in life.
10. People who matter: the family, manager, teammates, mentors or clients they deal with most, with a line on each about how to treat their messages. Create one file each in 04 people and a line in 04 people / index.md.
11. Brain dump: ask "tell me everything you are keeping in your head, messy is fine." Sort it into 01 todo files (todo, respond-to, waiting-on, recurring), 02 projects, 05 parked (with a trigger) and goals.md. Show them the sorted result and ask only about the dates and details you could not tell.
12. The next two weeks: fixed events and due dates. If a calendar connector is on, read it and confirm instead of asking. Add anything missing to todo.md.
13. Prefill from their tools: with their yes, read recent email and calendar, read-only, and suggest people, repeating items and sources they did not mention. Confirm each one before writing it, and mark suggestions "(inferred)" until they say yes. Say plainly which sources you could not read.
14. Background for drafting: roles, education and skills for resume-facts.md, and answers they give often for standard-answers.md (availability, how they describe their work, how to contact them). Skip any of these they do not need.

## Finish

- Run `fill_in.py --check` (or read about-me.md) and list any value still "FILL IN".
- Set "Set up on" in INDEX.md to today's date.
- Tell them in a few sentences what you filled in, what is still empty, and three things they can say next ("let's do today's run", "work mode", "add something to my list").
- Offer a first daily run, and say plainly which sources the run can and cannot read yet.
