"""Point 2: each phrase must stand in open questions of its idea; a phrase that only a kept question holds is a leak (never printed)."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check')
from chk import *; import packnums as N, points as P
def rx(ph):
    parts=[re.escape(re.sub(r'\s+',' ',p.strip())) for p in ph.split('...')]
    return re.compile(r'.*?'.join(p for p in parts if p),re.I|re.S)
for ch in CHS:
    F=N.famdata(ch); live={f:x for f,x in F.items() if not x['dele']}
    n_ph=eq=0; leak=0; none=0; diff=[]
    for I in P.ideas(ch):
        FS=[x for x in live.values() if x['idea']==I['name']]
        for n,l in I['L']:
            m=re.match(r'^2\. \*\*The board.s words:\*\* (.*)$',l)
            if not m: continue
            body=m.group(1); phs=re.findall(r'"([^"]+)" \((\d+)\)',body)
            if not phs: say('   no phrase',ch,n,body[:160]); continue
            for ph,c in phs:
                n_ph+=1; R=rx(ph)
                def hit(x): 
                    return any(R.search(re.sub(r'\s+',' ',r['stem'])) for r in [x['o']]+x['reg'])
                op=[x for x in FS if not x['sec'] and hit(x)]; opr=[x for x in op if x['reg']]
                sec=[x for x in FS if x['sec'] and hit(x)]
                if not op:
                    allop=[r for r in v.I if r['chapter']==ch and r['instance_id'] not in SEC and R.search(re.sub(r'\s+',' ',r['stem']))]
                    if sec and not allop: leak+=1; print('   PHRASE ONLY IN KEPT QUESTIONS, line',ch,n)
                    else: none+=1; say('   not found in the open questions of the idea',ch,n,repr(ph),c,'| open rows of the chapter holding it',len(allop))
                elif len(opr)<int(c): diff.append((n,ph,c,len(opr),len(op)))
                else: eq+=1
    print(ch,'phrases',n_ph,'found in at least as many open questions as printed',eq,'only in kept',leak,'not found',none)
    for d in diff: say('   fewer open questions than printed (line, phrase, printed, regular open, all open):',d)
