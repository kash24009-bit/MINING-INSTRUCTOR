"""Step 3, second look: the lines that are not checked quotes of open questions, with short windows; and what the short hits stand on. Counts only."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check2')
from chk import *; import quotes as Q
by=collections.defaultdict(list)
for r in v.I: by[label(r)].append(r)
def texts(r):
    st=v.steps.get(r['instance_id'],[])
    out=[r['stem'],r['options'],r['givens']]+[s['step_text'] for s in st]+[s['alt_accepted'] for s in st]
    c=v.cases.get(r['case_id'])
    if c: out.append(c['context'])
    return [t for t in out if t]
openrows=[r for r in v.I if r['instance_id'] not in SEC]; secrows=[r for r in v.I if r['instance_id'] in SEC]
reg=[r[k] for r in v.reg.values() for k in ('name','skeleton','asks_you_to','family','traps')]+[r['topic']+' '+r['limitation'] for r in v.syl.values()]
for ch in CHS:
    for name,p in (('Pack',PACK[ch]),('Bank',BANK[ch])):
        L=lines(p); ver=set()
        for q in Q.parse(p):
            r=by[q['lab']][0]
            if r['instance_id'] in SEC: print('SECRET QUOTE',ch,name,q['n']); continue
            ver.add(q['n']); ver|={n for n,_,_ in q['s']}
        cut=[i for i,l in enumerate(L,1) if l.startswith('## Reserved for mocks')] if name=='Bank' else [10**9]
        rest=[(n,l) for n,l in enumerate(L,1) if n not in ver and n<cut[0] and l.strip()]
        for W in (16,22,30):
            f=norm; ow=set(); sw=set()
            for t in [t for r in openrows for t in texts(r)]+reg:
                n=f(t)
                for i in range(max(0,len(n)-W+1)): ow.add(n[i:i+W])
            for r in secrows:
                if r['chapter']!=ch: continue
                for t in texts(r):
                    n=f(t)
                    for i in range(max(0,len(n)-W+1)): sw.add(n[i:i+W])
            only=sw-ow; hit=[]
            for n,l in rest:
                m=f(l); k=sum(m[i:i+W] in only for i in range(max(0,len(m)-W+1)))
                if k: hit.append((n,k))
            print(ch,name,'lines that are no checked quote',len(rest),f'· windows of {W} signs that only kept questions have: {sum(k for _,k in hit)} in {len(hit)} lines','->','PASS' if not hit else 'look at lines '+str([n for n,_ in hit][:25]))
