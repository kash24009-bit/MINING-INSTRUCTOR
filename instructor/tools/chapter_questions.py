"""chapter_questions.py - every question of a Physics chapter by the miner's pattern code, for writing its rules file (lane P8, 25 Dec 2026).

  python3 instructor/tools/chapter_questions.py <out folder> 09 10     -> <out folder>/q_09.txt ...
A question of the mock reserve or of held-2027.csv shows only its type and marks, never its words: she can read the chat."""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import *
v=Vault('PHY')
res=reserved_families(v)
held=set()
hp=os.path.join(LEDGERS,'held-2027.csv')
if os.path.exists(hp):
    for r in read_csv(hp):
        u=r.get('uid') or r.get('instance_id')
        if u in v.by: held.add(v.family(v.by[u]))
def show(f):
    cs=[c for c in v.copies[f] if c.get('vi_alt')!='y']
    cs=sorted(cs,key=lambda c:({'MAIN':0,'COMPT':1,'SQP':2,'VI':3}.get(kind(c),4),-int(c['year']),c['paper_code']))
    return cs[0]
for ch in sys.argv[2:]:
    rows=[r for r in v.I if r['chapter']==ch and r.get('vi_alt')!='y']
    fams=sorted({v.family(r) for r in rows})
    by=collections.defaultdict(list)
    for f in fams: by[v.code_of(v.by[f])].append(f)
    out=[]
    for c in sorted(by):
        g=v.reg.get(c,{})
        out.append(f"## {c} | {g.get('name')} | {g.get('family')} | {g.get('topic_id')} | n={len(by[c])}")
        for f in by[c]:
            r=show(f); m=fmt(v.marks(r) or v.marks(v.by[f]))
            if f in res or f in held:
                out.append(f"- [kept for papers] {r['q_type']} {m}m"); continue
            d=' DELETED' if v.deleted(v.by[f]) else ''
            fig=' FIG' if r['has_figure']=='y' else ''
            opt=(' — '+r['options']) if r['options'] else ''
            out.append(f"- {f} | {r['topic_id']} {r['q_type']} {m}m{fig}{d} {kind(r)} | {' '.join(r['stem'].split())}{opt}")
    open(os.path.join(sys.argv[1], f'q_{ch}.txt'), 'w', encoding='utf-8').write('\n'.join(out)+'\n')
    print(ch,len(fams),'families; kept for papers',sum(1 for f in fams if f in res or f in held),'| file chars',sum(len(x) for x in out))
