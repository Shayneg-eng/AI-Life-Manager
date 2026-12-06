#!/usr/bin/env python3
"""todo.md helper: lint, diff and find.

Always run with: python3 -I todo_lint.py ...   (FILE is a local copy of 01 todo / todo.md)

  python3 -I todo_lint.py FILE --lint [--today YYYY-MM-DD]
      Format and stale-line check: weekday/date mismatches, dates that have passed, relative-date
      words (tomorrow, next week), the word TODAY, undated items outside "someday" sections, very
      long lines, wrong heading levels, sections out of order or missing.
      It prints prompts to look at, not instructions: meaning changes and removals need the user.
  python3 -I todo_lint.py --diff BEFORE AFTER
      What changed between two copies (the read-back check after an edit: only intended lines differ).
  python3 -I todo_lint.py FILE --find WORD
      Only lines containing WORD (case-insensitive), with their section.
  python3 -I todo_lint.py FILE --section NAME
      Only one section (heading contains NAME).

Time zone: set the BRAIN_TZ environment variable (for example America/New_York) so "today" is
your date. Without it the computer's local date is used.
"""
import os
import re
import sys
import datetime
import difflib

WD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
WD_RE = r'(Mon|Tue|Tues|Wed|Thu|Thur|Thurs|Fri|Sat|Sun)(?:day|sday|nesday|rsday|urday)?'
DATE_RE = re.compile(r'\b' + WD_RE + r'\.?,?\s+(\d{1,2})/(\d{1,2})(?:/(\d{2,4}))?', re.I)
RELATIVE = re.compile(r'\b(tomorrow|tonight|yesterday|this week|next week|last week|this weekend|next month|soon|'
                      r'in a little bit|this (?:mon|tues|wednes|thurs|fri|satur|sun)day|'
                      r'next (?:mon|tues|wednes|thurs|fri|satur|sun)day)\b', re.I)
# Standard layout of 01 todo / todo.md, in order. "School" is optional (module 03).
SECTIONS = ['Today and soon', 'This week', 'Later', 'School', 'Personal and fun', 'Other']
OPTIONAL = ['School']
# Undated items are fine in these sections.
SOMEDAY = ('later', 'personal and fun', 'other')


def today_in_zone():
    name = os.environ.get('BRAIN_TZ', '').strip()
    if name:
        try:
            from zoneinfo import ZoneInfo
            return datetime.datetime.now(ZoneInfo(name)).date()
        except Exception:
            sys.exit('BRAIN_TZ is not a known time zone name: ' + name)
    return datetime.date.today()


def parse(path):
    """Yield dicts: kind (H1/H2/H3/chk/done/txt), text, section, sub, no (1-based line number)."""
    out, sec, sub = [], '', ''
    for i, raw in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
        line = raw.rstrip()
        m = re.match(r'^(#{1,6})\s+(.*)$', line)
        if m:
            lvl = len(m.group(1))
            if lvl == 2:
                sec, sub = m.group(2).strip(), ''
            elif lvl == 3:
                sub = m.group(2).strip()
            out.append(dict(kind='H%d' % lvl, text=m.group(2).strip(), section=sec, sub=sub, no=i))
            continue
        m = re.match(r'^\s*-\s+\[( |x|X)\]\s+(.*)$', line)
        if m:
            out.append(dict(kind='chk' if m.group(1) == ' ' else 'done', text=m.group(2).strip(),
                            section=sec, sub=sub, no=i))
        elif line.strip():
            out.append(dict(kind='txt', text=line.strip(), section=sec, sub=sub, no=i))
    return out


def guess_year(mo, d, today):
    best = None
    for y in (today.year - 1, today.year, today.year + 1):
        try:
            c = datetime.date(y, mo, d)
        except ValueError:
            continue
        if best is None or abs((c - today).days) < abs((best - today).days):
            best = c
    return best


def lint(ps, today):
    issues, seen = [], []
    for p in ps:
        if p['kind'] == 'H2':
            seen.append(p['text'])
        if p['kind'] in ('H4', 'H5', 'H6') and p['no'] > 1:
            issues.append((p['no'], p['section'], 'heading level should be ## (section) or ### (course)', p['text']))
    for a, b in zip(seen, seen[1:]):
        ia = next((i for i, s in enumerate(SECTIONS) if a.lower().startswith(s.lower())), None)
        ib = next((i for i, s in enumerate(SECTIONS) if b.lower().startswith(s.lower())), None)
        if ia is not None and ib is not None and ib < ia:
            issues.append((0, b, 'section out of the standard order (after "%s")' % a, ''))
    for s in SECTIONS:
        if s in OPTIONAL:
            continue
        if not any(x.lower().startswith(s.lower()) for x in seen):
            issues.append((0, s, 'standard section missing', ''))
    for p in ps:
        if p['kind'] not in ('chk', 'done'):
            continue
        t, sec = p['text'], p['section']
        someday = sec.lower().startswith(SOMEDAY)
        dates = []
        for m in DATE_RE.finditer(t):
            wd, mo, d, yr = m.group(1)[:3].title(), int(m.group(2)), int(m.group(3)), m.group(4)
            try:
                if yr:
                    y = int(yr) + (2000 if int(yr) < 100 else 0)
                    dtv = datetime.date(y, mo, d)
                else:
                    dtv = guess_year(mo, d, today)
            except ValueError:
                issues.append((p['no'], sec, 'impossible date %s %d/%d' % (wd, mo, d), t[:90]))
                continue
            if dtv is None:
                continue
            if WD[dtv.weekday()] != wd:
                issues.append((p['no'], sec, 'weekday mismatch: %s %d/%d is a %s' % (wd, mo, d, WD[dtv.weekday()]), t[:90]))
            dates.append(dtv)
        lead = DATE_RE.match(t)  # only a line that STARTS with its date is a dated item; later dates are history
        if lead and dates and dates[0] < today and not someday:
            issues.append((p['no'], sec, 'its date has passed (list it for the user, never delete silently)', t[:90]))
        if re.search(r'\bTODAY\b', t):
            issues.append((p['no'], sec, 'says TODAY: convert to weekday and date', t[:90]))
        r = RELATIVE.search(t)
        if r:
            issues.append((p['no'], sec, 'relative date wording "%s"' % r.group(0), t[:90]))
        if not dates and not someday:
            issues.append((p['no'], sec, 'no date on a non-someday item', t[:90]))
        if len(t) > 450:
            issues.append((p['no'], sec, 'very long line (%d chars): maybe two actions' % len(t), t[:90]))
        if '  ' in t:
            issues.append((p['no'], sec, 'stray spaces', t[:90]))
    print('lint for %s %s: %d prompt(s) (a look, not an instruction to edit; meaning changes and removals need the user)'
          % (WD[today.weekday()], today.isoformat(), len(issues)))
    for no, sec, msg, text in sorted(issues, key=lambda x: (x[0], x[1])):
        print('%4s [%s] %s%s' % (no or '-', sec[:22], msg, (' :: ' + text) if text else ''))


def diff(a_path, b_path):
    A = [l.rstrip() for l in open(a_path, encoding='utf-8').read().split('\n')]
    B = [l.rstrip() for l in open(b_path, encoding='utf-8').read().split('\n')]
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    n = 0
    print('lines before/after: %d/%d' % (len(A), len(B)))
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            continue
        n += 1
        for t in A[i1:i2]:
            print('- ' + t)
        for t in B[j1:j2]:
            print('+ ' + t)
        print()
    print('%d changed block(s); every other line is identical.' % n if n else 'No differences.')


def main():
    a = sys.argv[1:]

    def opt(name):
        if name in a:
            a.remove(name)
            return True
        return False

    def val(name):
        if name in a:
            i = a.index(name)
            v = a[i + 1]
            del a[i:i + 2]
            return v
        return None

    if opt('--diff'):
        if len(a) != 2:
            sys.exit('usage: todo_lint.py --diff BEFORE AFTER')
        return diff(a[0], a[1])
    find, section, today = val('--find'), val('--section'), val('--today')
    do_lint = opt('--lint')
    if not a:
        sys.exit(__doc__)
    ps = parse(a[0])
    if section:
        ps = [p for p in ps if section.lower() in (p['section'] + ' ' + p['sub']).lower()]
    if find:
        ps = [p for p in ps if find.lower() in p['text'].lower()]
    if do_lint:
        return lint(ps, datetime.date.fromisoformat(today) if today else today_in_zone())
    for p in ps:
        print('%4d [%s%s] %s %s' % (p['no'], p['section'][:18], ('/' + p['sub'][:12]) if p['sub'] else '',
                                   p['kind'], p['text'][:160]))


if __name__ == '__main__':
    main()
