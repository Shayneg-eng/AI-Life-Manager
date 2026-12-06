#!/usr/bin/env python3
"""Fill-in helper: reads the table "Fill-in values" in 10 reference / about-me.md and either lists
what is still empty or writes a copy of the folder with every fill-in replaced by its value.

Always run with: python3 -I fill_in.py ...   (ROOT is the brain folder, the one holding INDEX.md)

  python3 -I fill_in.py ROOT --check
      List every fill-in used in the folder, its value, and which are still "FILL IN" or missing from
      the table. Changes nothing.
  python3 -I fill_in.py ROOT --apply OUTDIR
      Copy ROOT to OUTDIR (which must not exist yet) and replace every fill-in in every .md file
      except about-me.md, which keeps its brackets so you can change a value and run this again.
  python3 -I fill_in.py ROOT --apply OUTDIR --force
      Do it even if some values are still "FILL IN" (they are left as they are).

A fill-in looks like a lowercase name with hyphens in square brackets. Checkboxes ("[ ]" and "[x]")
and links ("[text](url)") are never touched.
"""
import os
import re
import shutil
import sys

KEY = re.compile(r'\[([a-z][a-z0-9]*(?:-[a-z0-9]+)+|[a-z][a-z0-9]{2,})\](?!\()')
ABOUT = os.path.join('10 reference', 'about-me.md')


def read_values(root):
    path = os.path.join(root, ABOUT)
    if not os.path.exists(path):
        sys.exit('cannot find ' + path)
    vals = {}
    in_table = False
    for line in open(path, encoding='utf-8').read().split('\n'):
        if line.startswith('## 1.'):
            in_table = True
            continue
        if line.startswith('## ') and in_table:
            break
        if not in_table or not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 2:
            continue
        m = re.fullmatch(r'\[([a-z0-9-]+)\]', cells[0])
        if m:
            vals[m.group(1)] = cells[1]
    return vals


def md_files(root):
    for d, _, files in os.walk(root):
        for f in files:
            if f.endswith('.md'):
                yield os.path.join(d, f)


def usage(root):
    seen = {}
    for p in md_files(root):
        if os.path.relpath(p, root) == ABOUT:
            continue
        for m in KEY.finditer(open(p, encoding='utf-8').read()):
            seen.setdefault(m.group(1), set()).add(os.path.relpath(p, root))
    return seen


def main():
    a = sys.argv[1:]
    force = '--force' in a
    if force:
        a.remove('--force')
    if not a:
        sys.exit(__doc__)
    root = a[0]
    vals = read_values(root)
    seen = usage(root)
    empty = sorted(k for k in set(vals) | set(seen) if vals.get(k, 'FILL IN') in ('', 'FILL IN'))
    if '--check' in a:
        for k in sorted(set(vals) | set(seen)):
            v = vals.get(k)
            state = 'MISSING from about-me.md' if v is None else ('FILL IN' if v in ('', 'FILL IN') else v)
            print('%-26s %-5s %s' % ('[' + k + ']', '%dx' % len(seen.get(k, ())), state))
        print('\n%d fill-in(s) still empty or missing: %s' % (len(empty), ', '.join(empty) or 'none'))
        return
    if '--apply' in a:
        out = a[a.index('--apply') + 1]
        if os.path.exists(out):
            sys.exit('OUTDIR already exists: ' + out)
        if empty and not force:
            sys.exit('Still empty: %s\nFill them in (INSTRUCTIONS 10 setup-interview.md) or add --force.' % ', '.join(empty))
        shutil.copytree(root, out)
        changed = 0
        for p in md_files(out):
            if os.path.relpath(p, out) == ABOUT:
                continue
            text = open(p, encoding='utf-8').read()
            new = KEY.sub(lambda m: vals[m.group(1)] if vals.get(m.group(1), 'FILL IN') not in ('', 'FILL IN') else m.group(0), text)
            if new != text:
                open(p, 'w', encoding='utf-8').write(new)
                changed += 1
        print('wrote %s; changed %d file(s); %d fill-in(s) left unfilled' % (out, changed, len(empty)))
        return
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
