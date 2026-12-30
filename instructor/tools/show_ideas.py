"""show_ideas.py <root> <ch> codes|ideas [idea regex]
codes: every pattern code of the chapter with how many questions carry it, by topic; then the questions with no code
ideas: every idea of the chapter as the rules place it now, with each question on one line (reserved questions: code and type only, never their text)"""
import sys, collections, os, re
root, ch, mode = sys.argv[1], sys.argv[2], sys.argv[3]
pat = sys.argv[4] if len(sys.argv) > 4 else '.'
sys.path.insert(0, os.path.join(root, 'instructor/tools'))
import pack
from milib import label, fmt, kind
C = pack.Chapter('CHE', ch); v = C.v
short = pack.short
def line(f, n=120):
    r = v.by[f]; c = v.code_of(r)
    if C.reserved(f):
        return f"   (reserved) {c or 'NO CODE'} {r['q_type']} [{fmt(v.marks(r))}] {v.reg[c]['name'][:90] if c else ''}"
    s = C.show(f)
    return f"   {label(s)} | {c or 'NO CODE'} {r['q_type']} [{fmt(v.marks(s) or v.marks(r))}] {short(r['stem'], n)}" + (f" — {short(r['options'], 70)}" if r['options'] else '') + (' {fig}' if r['has_figure']=='y' else '')
if mode == 'codes':
    g = collections.defaultdict(list)
    for f in C.fams:
        g[(v.by[f]['topic_id'], v.code_of(v.by[f]) or '')].append(f)
    top = None
    for (t, c), fs in sorted(g.items()):
        if t != top:
            top = t; print(f"\n== {t} {v.syl.get(t,{}).get('topic','?')}")
        if c:
            ty = collections.Counter(v.by[f]['q_type'] for f in fs)
            print(f"{c} n={len(fs)} (reserved {sum(C.reserved(f) for f in fs)}) {dict(ty)} | {v.reg[c]['family']} | {v.reg[c]['name']}")
        else:
            print(f'-- no code: {len(fs)}')
            for f in fs: print(line(f, 150))
else:
    g = collections.OrderedDict()
    for f in C.fams:
        sec, name, key = C.idea_of(f); g.setdefault((tuple(pack.sec_key(sec[0])) if sec[0] != '?' else (99,), sec, name), []).append(f)
    for (k, sec, name), fs in sorted(g.items(), key=lambda x: (x[0][0], -len(x[1]))):
        if not re.search(pat, name, re.I): continue
        mk = sum(v.marks(v.by[f]) for f in fs if C.regular(f))
        print(f"\n### §{sec[0]} {sec[1]} | {name} | {len(fs)} questions, {fmt(mk)} marks")
        for f in sorted(fs, key=lambda f: (v.code_of(v.by[f]), v.by[f]['q_type'])): print(line(f))
