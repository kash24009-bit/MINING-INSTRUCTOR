"""Step 3: does any wording of a reserved or held question (all copies, and unlinked repeats) stand in a Pack or Bank? Counts and PASS/FAIL only."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check2')
from chk import *
W=40
MODES={'words':words, 'signs':norm}
def texts(r):
    st=v.steps.get(r['instance_id'],[])
    out=[('stem',r['stem']),('options',r['options']),('givens',r['givens'])]+[('scheme',s['step_text']) for s in st]+[('scheme-alt',s['alt_accepted']) for s in st]
    c=v.cases.get(r['case_id'])
    if c: out.append(('case',c['context']))
    out+=[('figure',f['description']) for f in v.figs.get(r['instance_id'],[])]
    if r['instance_id'] in LEAD: out.append(('lead',LEAD[r['instance_id']]))
    return [(k,t) for k,t in out if t]
def split_options(o): return re.split(r'\s*\|\s*(?=[A-Da-d]\))',o or '')
openrows=[r for r in v.I if r['instance_id'] not in SEC]; secrows=[r for r in v.I if r['instance_id'] in SEC]
OW={}; OF={}
for mode,f in MODES.items():
    w=set(); full=set()
    for r in openrows:
        for k,t in texts(r):
            n=f(t); full.add(n)
            for i in range(max(0,len(n)-W+1)): w.add(n[i:i+W])
        for o in split_options(r['options']): full.add(f(o))
    OW[mode]=w; OF[mode]=full
for ch in CHS:
    print('== chapter',ch)
    doc={'Pack':lines(PACK[ch]),'Bank':lines(BANK[ch])}
    cut=[i for i,l in enumerate(doc['Bank']) if l.startswith('## Reserved for mocks')][0]
    endlist='\n'.join(doc['Bank'][cut:]); body={'Pack':doc['Pack'],'Bank':doc['Bank'][:cut]}
    allsec=[r for r in secrows if r['chapter']==ch]
    for scope,rows in (('this chapter',allsec),('other chapters',[r for r in secrows if r['chapter']!=ch])):
        for mode,f in MODES.items():
            for name in ('Pack','Bank'):
                J=[f(l) for l in body[name]]; whole=''.join(J); pos=[i for i,n in enumerate(J) for _ in n]
                docw=collections.defaultdict(list)
                for i in range(max(0,len(whole)-W+1)): docw[whole[i:i+W]].append(pos[i])
                hits=collections.defaultdict(set); nwin=shared=short=0; shorthit=collections.defaultdict(set); cover={}
                for r in rows:
                    for k,t in texts(r):
                        n=f(t)
                        if len(n)>=W:
                            tot=len(n)-W+1; got=0
                            for i in range(tot):
                                w=n[i:i+W]; nwin+=1
                                if w in docw:
                                    got+=1
                                    if w in OW[mode]: shared+=1
                                    else: hits[(k,v.family(r))].update(docw[w])
                            if k in('stem','scheme','options'): cover[(k,v.family(r))]=max(cover.get((k,v.family(r)),0),got/tot)
                        elif len(n)>=14:
                            short+=1
                            if n not in OF[mode]:
                                for i,j in enumerate(J):
                                    if n in j: shorthit[(k,v.family(r))].add(i)
                sk=collections.Counter(k for k,_ in shorthit)
                big=collections.Counter(k for (k,_),c in cover.items() if c>=.5)
                print(f'  {scope:14s} {mode:5s} {name}: rows {len(rows)}, windows {nwin}, shared with an open question {shared}, families hit {len({x for _,x in hits})} {dict(collections.Counter(k for k,_ in hits))} -> {"PASS" if not hits else "FAIL"} | half or more of a text present anyway: {dict(big)} | short texts {short}, in the file and in no open question: {dict(sk)}')
                if hits: print('     lines:',sorted({i+1 for s in hits.values() for i in s})[:40])
                if shorthit: print('     short, lines:',sorted({i+1 for s in shorthit.values() for i in s})[:30])
    bodytext={n:'\n'.join(b) for n,b in body.items()}; openl={label(r) for r in openrows}
    for name in ('Pack','Bank'):
        lab=uid=0
        for r in secrows:
            l=label(r)
            if l not in openl and re.search(re.escape(l)+r'(?![\w(])',bodytext[name]): lab+=1
            if re.search(r'(?<![\w-])'+re.escape(r['instance_id'])+r'(?![\w-])',bodytext[name]): uid+=1
        print(f'  labels of kept rows in the {name} before its end list: {lab}; uids: {uid} ->','PASS' if not lab+uid else 'FAIL')
    listed=set(re.findall(r'(?<![\w-])\d{4}[A-Z]?\d?-[\w]+-Q[\w-]+',endlist)); want={r['instance_id'] for r in v.I if r['chapter']==ch and v.family(r) in RESF}
    heldin=sum(u in {r['instance_id'] for r in v.I if v.family(r) in HELDF} for u in listed); rep=sum(u in v.by and v.family(v.by[u]) in REPF for u in listed)
    print(f'  end list: {len(listed)} uids; reserved copies in the vault {len(want)}; listed not reserved {len(listed-want)}; reserved not listed {len(want-listed)}; held uids there {heldin}; repeats there {rep} ->','PASS' if not heldin else 'FAIL')
