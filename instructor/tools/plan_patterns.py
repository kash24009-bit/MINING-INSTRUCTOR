#!/usr/bin/env python3
"""Plan patterns. (MI-01 §4, MI-04 §2), computed from the loaded vaults.

For each subject and year: are the papers, the schemes and the year check done
(every non-DEFERRED line of the vault's own PROGRESS.md ticked)? Which pattern lines
(S5 with no scheme, S6, S7, S8) are still open, so which `Patterns <year>.` sessions
the subject's mining repository needs, in order, with a usage estimate from the two
measured numbers in MI-04 §2:
  - S6: the Maths sample paper's 54 rows took 40 minutes (4 Dec 2026);
  - S7 + S8: Physics owed about 10 to 12 closing sessions for its five years,
    so about 2 sessions a year.
Writes instructor/PLAN-PATTERNS.md and prints it.
"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from milib import Vault, NAMES, ROOT, kind  # noqa: E402

S6_MIN_PER_ROW = 40 / 54
CLOSE_SESSIONS_PER_YEAR = (10 / 5, 12 / 5)
LINE = re.compile(r'^- \[( |x)\] (Y(\d{4})|B0) (\S+)\s*(.*)$')


def progress(sub):
    out = []
    for ln in open(os.path.join(ROOT, 'work/vaults', sub, 'PROGRESS.md')):
        m = LINE.match(ln.rstrip())
        if not m:
            continue
        done, _, year, step, rest = m.groups()
        out.append({'done': done == 'x', 'year': year or 'SQP', 'step': step,
                    'text': (step + ' ' + rest), 'deferred': 'DEFERRED' in rest})
    return out


def is_pattern(l):
    return l['step'] in ('S6', 'S7', 'S8') or (l['step'] == 'S5' and l['deferred'])


def open_q(sub):
    p = os.path.join(ROOT, 'work/vaults', sub, 'QQUEUE.md')
    return sum(1 for ln in open(p) if re.match(r'- \[Q-\d+ · [^\]]*· open', ln)) if os.path.exists(p) else 0


def main():
    L = ["# Plan patterns (MI-01 §4)\n",
         "*Computed on 11 Dec 2026 by `instructor/tools/plan_patterns.py` from the vaults that `tools/mi.py` loaded "
         "(each vault's own PROGRESS.md, STATE.json and INSTANCES). A vault is a snapshot: mining that ran after it "
         "was saved shows up at the next load. Usage: S6 at 40 minutes per 54 rows (measured, 4 Dec 2026); "
         "S7 and S8 at about 2 sessions a year (Physics owed 10 to 12 closing sessions for 5 years).*\n"]
    for sub in ('PHY', 'MAT', 'CHE'):
        v = Vault(sub)
        st = json.load(open(os.path.join(ROOT, 'work/vaults', sub, 'STATE.json')))
        src = dict(l.split(': ', 1) for l in open(os.path.join(ROOT, 'work/vaults', sub, 'SOURCE.txt')).read().splitlines() if ': ' in l)
        pr = progress(sub)
        years = sorted({l['year'] for l in pr if l['year'] != 'SQP'})
        rows = collections.Counter(r['year'] for r in v.I)
        coded = collections.Counter(r['year'] for r in v.I if v.code_of(r))
        L.append(f"\n## {NAMES[sub]}\n")
        L.append(f"Vault: batch {st['batch']}, saved {st['created_utc'][:10]} (`{src.get('file', '?').rsplit('/', 1)[-1]}`). "
                 f"Years closed: {', '.join(st['years_closed']) or 'none'}. Questions left open in its queue (never blocking): {open_q(sub)}.\n")
        L.append("| Year | Rows | Coded | Papers, schemes and year check | Pattern lines still open |")
        L.append("|---|---|---|---|---|")
        ready, waiting, sessions = [], [], []
        for y in years:
            ls = [l for l in pr if l['year'] == y]
            mining_open = [l for l in ls if not l['done'] and not is_pattern(l)]
            pat_open = [l for l in ls if not l['done'] and is_pattern(l)]
            yc = [l for l in ls if l['step'] == 'YC']
            if mining_open:
                kinds = collections.Counter(l['step'] for l in mining_open)
                mo = 'not done: ' + ', '.join(f"{n} {k} line{'s' * (n != 1)}" for k, n in sorted(kinds.items()))
                waiting.append(y)
            else:
                mo = 'done' + ('' if yc else ' (no year-check line in its plan)')
                ready.append(y)
            po = ', '.join(sorted({l['step'] + (' (no scheme)' if l['step'] == 'S5' else '') for l in pat_open})) or 'none'
            L.append(f"| {y} | {rows[y]} | {coded[y]} | {mo} | {po} |")
            if pat_open:
                uncoded = rows[y] - coded[y]
                s6 = any(l['step'] == 'S6' for l in pat_open)
                mins = uncoded * S6_MIN_PER_ROW if s6 else 0
                sessions.append((y, not mining_open, s6, uncoded, mins,
                                 any(l['step'] == 'S5' for l in pat_open),
                                 any(l['step'] in ('S7', 'S8') for l in pat_open)))
        L.append('')
        L.append(f"**Ready for the pattern phase now:** {', '.join(ready) or 'no year'}. "
                 f"**Still mining:** {', '.join(waiting) or 'nothing'}.\n")
        if sessions:
            L.append("**`Patterns <year>.` sessions it needs, in order (oldest year first, each year only once its mining is done):**\n")
            tot_min, tot_close = 0.0, 0
            for y, ok, s6, unc, mins, s5, s78 in sessions:
                parts = []
                if s6:
                    parts.append(f"S6 for {unc} rows (about {mins / 60:.1f} hours" + ('; more once the year\'s remaining papers are mined' if not ok else '') + ")")
                if s5:
                    parts.append("S5 TRANSFERRED/INFERRED steps for its papers with no scheme")
                if s78:
                    parts.append("S7 and S8 (about 2 sessions)")
                L.append(f"- `Patterns {y}.`: " + '; '.join(parts) + ('' if ok else ' · waits until the year\'s mining is done') + '.')
                tot_min += mins
                tot_close += 1 if s78 else 0
            lo, hi = tot_close * CLOSE_SESSIONS_PER_YEAR[0], tot_close * CLOSE_SESSIONS_PER_YEAR[1]
            L.append(f"\nIn all: about {tot_min / 60:.1f} hours of S6 sorting, plus about {lo:.0f}" + (f" to {hi:.0f}" if round(hi) != round(lo) else '') + " sessions of S7 and S8.\n")
        mo = [l for l in pr if not l['done'] and not is_pattern(l)]
        if mo:
            L.append("**Mining lines still open (the subject's own Go sessions, not the pattern phase):**\n")
            for l in mo:
                L.append(f"- {l['year']} {l['text'][:150]}")
            L.append('')
    txt = '\n'.join(L) + '\n'
    open(os.path.join(ROOT, 'instructor', 'PLAN-PATTERNS.md'), 'w').write(txt)
    print(txt)


if __name__ == '__main__':
    main()
