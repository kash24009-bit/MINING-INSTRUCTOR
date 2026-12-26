#!/usr/bin/env python3
"""build_pe_eng_mocks.py - three mocks each for PE and English with their KEYs (MI-00 D18 · 6): whole real board papers, the newest,
in the look of the prediction papers. PE: main 2026, compartment 2026, main 2025. English: the first sets of three 2026 series (the
ones the Packs had quoted least). Each question is the board's own print; prints counts only.
usage: python3 instructor/tools/build_pe_eng_mocks.py pe|english"""
import csv, os, sys
import sheet
from sheet import esc
OUT = 'papers/mocks'; TODAY = '2026-12-25'
KEYTOP = '<p class="note">For your teacher: attach with your photographed answers. Don\'t open it before.</p><p class="note">Every line is the board\'s own marking scheme with its marks. “Also paid” lists other points the scheme accepts.</p>'
def ledger(root, name, rows):
    f = os.path.join(root, 'instructor/ledgers/incoming/pe-english-mocks.csv'); old = [r for r in list(csv.reader(open(f)))[1:] if r[1] not in {x[1] for x in rows}] if os.path.exists(f) else []
    with open(f, 'w', newline='') as h: w = csv.writer(h); w.writerow(['date', 'paper', 'source paper', 'uid']); w.writerows(old + rows)
def pe():
    import build_pe_2027 as B, pe_core as K
    rows = []
    for i, pid in K.MOCKS.items():
        o = sorted([q.uid for q in K.QS if q.pid == pid], key=lambda u: int(K.BY[u].no)); assert len(o) == 37; B.paper(f'Mock PE {i}', f'Mock PE {i}', o, OUT); rows += [[TODAY, f'Mock PE {i}', pid, r['instance_id']] for u in o for r in K.BY[u].rows]
    ledger(K.ROOT, 'pe', rows)
def english():
    import build_eng_2027 as B, eng_core as E
    rows = []
    for i, pid in B.PLAN['mocks'].items():
        got = {}
        for u in sorted([u for u in E.US if u.pid == pid], key=lambda u: (u.q, u.side, B.ROM.index(u.part) if u.part else 0)): got.setdefault(str(u.q), []).append(u.uid)
        B.whole(f'Mock English {i}', f'Mock English {i}', got, OUT); rows += [[TODAY, f'Mock English {i}', pid, r['instance_id']] for v in got.values() for x in v for r in E.BY[x].rows]
    ledger(E.ROOT, 'eng', rows)
if __name__ == '__main__': {'pe': pe, 'english': english}[sys.argv[1]]()
