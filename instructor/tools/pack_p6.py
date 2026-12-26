#!/usr/bin/env python3
"""pack_p6.py <SUB> <ch>: builds a Pack and Bank with the newest pack.py plus instructor/tools/pack_p6.patch (lane P6, 25 Dec 2026).

pack.py stays as it is on disk; the patch (offered to lane ONE) goes on a copy in work/. It mends: value points, traps and MCQ patterns print
whole instead of cut in the middle; the miner's own words print as *[note: ...]*; a scheme cell with two marks prints once; the board's words
keep their capitals; a part whose lead-in stands only in the vault's `givens` gets it as a note; one line under a section heading where
PHY-pack-notes.csv has one. If the patch no longer fits a changed pack.py, the build stops; if pack.py has it already, it is left out.
Size: as many ideas as fit in 30 KB get their full model answer (at least the 5 most asked, then pack.py's own rule up to 34 KB)."""
import csv, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); SRC, PATCH = os.path.join(HERE, 'pack.py'), os.path.join(HERE, 'pack_p6.patch')
sys.path.insert(0, HERE)


def load():
    git = lambda *a: subprocess.run(['git', '-C', ROOT, 'apply', *a, PATCH], capture_output=True, text=True)
    if not git('--reverse', '--check').returncode:
        print('pack.py holds the patch already'); text = open(SRC, encoding='utf-8').read()
    else:
        out = os.path.join(ROOT, 'work', 'p6', 'pack_mended.py'); os.makedirs(os.path.dirname(out), exist_ok=True)
        r = subprocess.run(['patch', '-s', '-F0', '-r', '-', '-o', out, SRC, PATCH], capture_output=True, text=True)
        if r.returncode:
            sys.exit('STOP: pack.py has changed and the patch no longer fits:\n' + (r.stdout + r.stderr)[-800:])
        text = open(out, encoding='utf-8').read()
    ns = {'__name__': 'pack_mended', '__file__': SRC}; exec(compile(text, SRC, 'exec'), ns); return ns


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
