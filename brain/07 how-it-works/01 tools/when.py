#!/usr/bin/env python3
"""Date helper so weekdays, business days and time-zone conversions are computed, never estimated.

Run with: python3 -I when.py ...
Set your time zone with the BRAIN_TZ environment variable (an IANA name such as America/New_York,
Europe/London or Asia/Tokyo). If it is not set, the computer's own local zone is used.
Dates are M/D, M/D/YYYY or YYYY-MM-DD; a date with no year means the one closest to today.

  when.py 11/18                        weekday of a date, and how many days from today
  when.py 11/3 11/9                    business days between (counts Mon-Fri after the first date,
                                       up to and including the second)
  when.py 11/3 11/9 --skip 11/26,11/27 same, not counting the listed days (holidays, breaks)
  when.py --utc 2026-11-10T04:59:00Z   a UTC time (from a web page or an email header) in your zone
  when.py --week [N]                   the next N days (default 14) with weekdays
  when.py --check "Thu 11/12" "Mon 11/30"   does each weekday match its date?
  add --today YYYY-MM-DD to any command to pretend today is that date
"""
import os
import re
import sys
import datetime as dt

try:
    from zoneinfo import ZoneInfo
except ImportError:  # very old Python
    ZoneInfo = None

WD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']


def get_tz():
    name = os.environ.get('BRAIN_TZ', '').strip()
    if name and ZoneInfo:
        try:
            return ZoneInfo(name)
        except Exception:
            sys.exit('BRAIN_TZ is not a known time zone name: ' + name)
    return None  # local zone


TZ = get_tz()


def now_local():
    n = dt.datetime.now(dt.timezone.utc)
    return n.astimezone(TZ) if TZ else n.astimezone()


# "Today" is the date in YOUR zone, whatever zone the computer's clock is in.
TODAY = now_local().date()


def parse(s):
    s = s.strip()
    m = re.fullmatch(r'(\d{4})-(\d{1,2})-(\d{1,2})', s)
    if m:
        return dt.date(int(m[1]), int(m[2]), int(m[3]))
    m = re.fullmatch(r'(\d{1,2})/(\d{1,2})(?:/(\d{2,4}))?', s)
    if not m:
        sys.exit('cannot read date: ' + s)
    mo, da = int(m[1]), int(m[2])
    if m[3]:
        y = int(m[3])
        return dt.date(y + 2000 if y < 100 else y, mo, da)
    c = []
    for y in (TODAY.year - 1, TODAY.year, TODAY.year + 1):
        try:
            c.append(dt.date(y, mo, da))
        except ValueError:
            pass
    if not c:
        sys.exit('impossible date: ' + s)
    return min(c, key=lambda d: abs((d - TODAY).days))


def nice(d):
    return '%s %d/%d/%d' % (WD[d.weekday()], d.month, d.day, d.year)


def to_local(u):
    """Naive UTC datetime -> aware datetime in the chosen zone."""
    aware = u.replace(tzinfo=dt.timezone.utc)
    return aware.astimezone(TZ) if TZ else aware.astimezone()


def main():
    global TODAY
    a = sys.argv[1:]
    if '--today' in a:
        i = a.index('--today')
        TODAY = parse(a[i + 1])
        del a[i:i + 2]
    if not a:
        sys.exit(__doc__)
    if a[0] == '--utc':
        for s in a[1:]:
            u = dt.datetime.fromisoformat(s.replace('Z', '').replace('z', '')[:19])
            e = to_local(u)
            print('%s UTC = %s %d/%d/%d, %s %s' % (
                s, WD[e.weekday()], e.month, e.day, e.year,
                e.strftime('%I:%M %p').lstrip('0'), e.strftime('%Z')))
        return
    if a[0] == '--week':
        n = int(a[1]) if len(a) > 1 else 14
        for i in range(n):
            d = TODAY + dt.timedelta(days=i)
            print(nice(d) + (' <- today' if i == 0 else ''))
        return
    if a[0] == '--check':
        for s in a[1:]:
            m = re.search(r'([A-Za-z]{3})[a-z]*\.?,?\s+(\d{1,2}/\d{1,2}(?:/\d{2,4})?)', s)
            if not m:
                print('?? cannot read: ' + s)
                continue
            d = parse(m[2])
            ok = WD[d.weekday()] == m[1][:3].title()
            print(('OK ' if ok else 'WRONG ') + s + ('' if ok else ' -> %s' % nice(d)))
        return
    skip = set()
    if '--skip' in a:
        i = a.index('--skip')
        skip = {parse(x) for x in a[i + 1].split(',')}
        del a[i:i + 2]
    if len(a) == 1:
        d = parse(a[0])
        n = (d - TODAY).days
        print('%s (%s)' % (nice(d), 'today' if n == 0 else '%d days from today' % n if n > 0 else '%d days ago' % -n))
        return
    s, e = parse(a[0]), parse(a[1])
    if e < s:
        s, e = e, s
    n, d = 0, s
    while d < e:
        d += dt.timedelta(days=1)
        if d.weekday() < 5 and d not in skip:
            n += 1
    print('%s -> %s: %d business day(s) elapsed (%d calendar days)%s'
          % (nice(s), nice(e), n, (e - s).days,
             ', skipping %d listed day(s)' % len(skip) if skip else ''))


if __name__ == '__main__':
    main()
