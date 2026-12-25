#!/usr/bin/env python3
"""pack_p6.py <SUB> <ch>: builds a Pack and Bank with the newest pack.py and the mends below (lane P6, 25 Dec 2026; offered to lane ONE).

pack.py stays as it is on disk. Each mend is put into its text in memory, and only where its old text stands exactly once; a mend that
pack.py has taken over is skipped; anything else stops the build, so a changed pack.py is never mended wrongly.
Its own data: instructor/packs/PHY-pack-notes.csv (kind, key, text):
  lead     key = uid: a part whose lead-in the vault keeps only in `givens`; the facts print after the question as *[note: ...]*
  section  key = "<ch> <section>": one line under that section's heading
Size: as many ideas as fit in 30 KB get their full model answer (at least the 5 most asked, then pack.py's own rule up to 34 KB)."""
import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'pack.py')
sys.path.insert(0, HERE)
MENDS = [
 ('a scheme cell with two marks prints once', """        out = [f"    - {mark_notes(' '.join(s['step_text'].split()))} **[{s['marks']}]**" for s in st]
""", """        runs = []                                # a cell the scheme prints once with two marks stands in the vault as two equal lines
        for s in st:
            t = ' '.join(s['step_text'].split())
            if runs and runs[-1][0] == t:
                runs[-1][1].append(s['marks'])
            else:
                runs.append((t, [s['marks']]))
        out = [f"    - {mark_notes(t)} **[{' + '.join(m)}]**" for t, m in runs]
"""),
 ("the board's words keep their capitals (M' is not m')", "collections.Counter(short(v.by[f]['command_verb'], 60).lower() for f in reg + sqp",
  "collections.Counter(as_printed(short(v.by[f]['command_verb'], 60)) for f in reg + sqp"),
 ('its helper', "\n\nclass Chapter:\n", """

def as_printed(t):
    \"\"\"only the first word's capital goes, so that "Define" and "define" count as one; symbols keep theirs\"\"\"
    return t[:1].lower() + t[1:] if t[1:2].islower() else t


class Chapter:
"""),
 ('a lead-in the vault keeps in its givens', """            txt += ' — ' + r['options']
""", """            txt += ' — ' + r['options']
        if full and r['instance_id'] in LEAD:
            txt += f" *[note: given above this part in the paper: {LEAD[r['instance_id']] or r['givens']}]*"
"""),
 ('a line under a section heading', """            L.append(f"\\n## §{k[0]} {k[1]}\\n")
""", """            L.append(f"\\n## §{k[0]} {k[1]}\\n")
            if f"{ch} {k[0]}" in SECTION:
                L.append(f"*{SECTION[ch + ' ' + k[0]]}*\\n")
"""),
]


def load():
    src, told = open(SRC, encoding='utf-8').read(), []
    for name, old, new in MENDS:
        if src.count(old) == 1 and new not in src:
            src = src.replace(old, new)
        elif new in src:
            told.append(name)
        else:
            sys.exit(f'STOP: pack.py has changed, this mend no longer fits: {name}')
    if told:
        print('already in pack.py:', '; '.join(told))
    p = os.path.join(HERE, '..', 'packs', 'PHY-pack-notes.csv')
    N = list(csv.DictReader(open(p, encoding='utf-8'))) if os.path.exists(p) else []
    ns = {'__name__': 'pack_mended', '__file__': SRC, 'LEAD': {r['key']: r['text'] for r in N if r['kind'] == 'lead'},
          'SECTION': {r['key']: r['text'] for r in N if r['kind'] == 'section'}}
    exec(compile(src, SRC, 'exec'), ns)
    return ns


def main(sub, ch):
    P = load(); build, body_kb = P['build'], P['body_kb']; pul = os.path.join(P['LEDGERS'], 'pack_used.csv'); before = open(pul).read()
    build(sub, ch, 5, None); n = len(list(csv.DictReader(open(os.path.join(P['ROOT'], f'instructor/packs/{sub}-CH{ch}-ideas.csv'), encoding='utf-8'))))
    tries = [(r, None, 30) for r in range(n, 5, -1)] + [(5, None, 34), (4, None, 34)] + [(4, f, 34) for f in range(n - 1, 11, -1)] + \
            [(3, None, 34)] + [(3, f, 34) for f in range(n - 1, 12, -1)] + [(2, None, 34)] + [(2, f, 34) for f in range(n - 1, 5, -1)]
    for nrich, nfull, cap in tries:
        open(pul, 'w').write(before); pk, bk, used, C = build(sub, ch, nrich, nfull)
        if body_kb(pk) <= cap:
            break
    print(f'full model answers: {nrich} of {n} ideas; full entries: {nfull or "all"}')
    ok, kb = P['gate'](sub, ch, pk, used, C)
    print('PACK GATE', 'PASS' if ok else 'FAIL', os.path.basename(pk), f'{kb:.1f} KB; Bank {os.path.getsize(bk) / 1024:.1f} KB; quoted {len(used)}')


if __name__ == '__main__':
    main(*sys.argv[1:3])
