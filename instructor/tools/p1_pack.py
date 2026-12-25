"""p1_pack.py <chapter> - builds a Maths Pack with the shared pack.py, unchanged, plus three things (lane P1, 25 Dec 2026):
  1. an unreserved question that prints the same question as a reserved one (p1_same.py) is kept back like a held one: counted, never quoted;
  2. as many ideas as fit get the full model answer, the most marks first (pack.py stops at 6 for Maths and takes the most-asked, which are
     often one-mark MCQs, so the 3- and 5-mark ideas only pointed at the Bank although there was room);
  3. the glance page names the questions the board printed again word for word in a later paper.
Everything else, the gate included, is pack.py's own."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p1_same
from milib import LEDGERS, kind, label

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pack.py'), encoding='utf-8').read()


def swap(old, new, n=1):
    global src
    assert src.count(old) == n, f'pack.py changed: {src.count(old)} x {old[:70]}'
    src = src.replace(old, new)


swap("rich = {k for k in rank[:(RICH.get(sub, 8) if nrich is None else nrich)]}",
     "bymarks = sorted(keys, key=lambda k: (-stats(ideas[k])[4], -len(stats(ideas[k])[0])))\n    rich = {k for k in bymarks[:(RICH.get(sub, 8) if nrich is None else nrich)]}")
swap("if nfull is not None and k not in rank[:nfull]:", "if nfull is not None and k not in bymarks[:nfull]:")
swap('''    L.append("\\n**NCERT star lines and case-passage sources:**''', '''    L.extend(AGAIN(C, used))
    L.append("\\n**NCERT star lines and case-passage sources:**''')


def again(C, used):
    """pairs of usable regular or VI board questions with the same maths in two different years, the earlier one first"""
    v, by = C.v, {}
    for f in C.fams:
        if C.reserved(f) or v.deleted(v.by[f]) or not C.board(f):
            continue
        r = C.show(f)
        b = p1_same.body(r)
        if len(b) >= 9:
            by.setdefault((b, p1_same.opts(r)), []).append(r)
    out = []
    for rs in by.values():
        rs.sort(key=lambda r: (r['year'], r['exam'] != 'MAIN', r['paper_code']))
        if len({r['year'] for r in rs}) > 1:
            out.append(rs)
    if not out:
        return []
    out.sort(key=lambda rs: (rs[-1]['year'], rs[0]['paper_code']), reverse=True)
    for rs in out:
        used.update(r['instance_id'] for r in rs)
    n = len(out)
    return [f"\n**Printed again, the same question in a later year:** {n} question{'s' * (n != 1)} of those quoted here: " + '; '.join(' → '.join(label(r) for r in rs) for rs in out[:12])
            + ('; and more in the Bank' if n > 12 else '') + '.']


P = {'__name__': 'pack_p1', '__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pack.py'), 'AGAIN': again}
exec(compile(src, 'pack.py (p1)', 'exec'), P)
_init = P['Chapter'].__init__


def init(self, sub, ch):
    _init(self, sub, ch)
    self.repeats = p1_same.same(self)
    self.hfam |= set(self.repeats)
    self.kept |= {c['instance_id'] for f in self.repeats for c in self.v.copies[f]}


P['Chapter'].__init__ = init

if __name__ == '__main__':
    ch, pul = sys.argv[1], os.path.join(LEDGERS, 'pack_used.csv')
    before = open(pul, encoding='utf-8').read()
    n = len(P['read_csv'](os.path.join(P['ROOT'], f'instructor/packs/MAT-CH{ch}-ideas.csv'))) or 30
    n = max(n, 24)
    tries = [(r, None) for r in range(n, 3, -1)] + [(4, f) for f in range(30, 11, -1)] + [(3, None)] + [(3, f) for f in range(30, 12, -1)]
    last = None
    for nrich, nfull in tries:
        open(pul, 'w', encoding='utf-8').write(before)
        pk, bk, used, C = P['build']('MAT', ch, nrich, nfull)
        if P['body_kb'](pk) <= 34:
            break
    ideas = P['read_csv'](os.path.join(P['ROOT'], f'instructor/packs/MAT-CH{ch}-ideas.csv'))
    print(f"ideas {len(ideas)}; full model answers on {min(nrich, len(ideas))}; full entries on {nfull or 'all'}; kept back as repeats of reserved questions: {len(C.repeats)}")
    ok, kb = P['gate']('MAT', ch, pk, used, C)
    print('PACK GATE', 'PASS' if ok else 'FAIL', os.path.basename(pk), f'{kb:.1f} KB; Bank {os.path.getsize(bk) / 1024:.1f} KB; quoted {len(used)}')
    sys.exit(0 if ok else 1)
