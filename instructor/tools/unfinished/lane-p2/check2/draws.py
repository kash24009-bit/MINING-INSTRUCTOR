"""Step 1: the official draw (seed 26), each item judged against the vault with my own code."""
import sys, subprocess; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check2')
from chk import *; import packnums as N, quotes as Q
from milib import TYPE_WORDS
TW={**TYPE_WORDS,'CON':'explain or give reason','PRF':'proof'}
by=collections.defaultdict(list)
for r in v.I: by[label(r)].append(r)
ws=Q.ws; num=Q.num
def merged(st):
    mg=[]
    for x in st:
        if mg and ws(mg[-1]['step_text'])==ws(x['step_text']): mg[-1]=dict(mg[-1],marks=f"{num(mg[-1]['marks']) if '+' not in str(mg[-1]['marks']) else mg[-1]['marks']} + {num(x['marks'])}")
        else: mg.append(dict(x))
    return mg
for ch in CHS:
    out=subprocess.run([sys.executable,'-B','instructor/tools/pack_check.py',PACK[ch],'--seed','77'],capture_output=True,text=True).stdout
    open(f'/tmp/claude-0/s/886891288772/scratchpad/check2/draw{ch}.txt','w',encoding='utf-8').write(out)
    L=out.splitlines(); print('==',ch,L[0])
    F=N.famdata(ch); live={f:x for f,x in F.items() if not x['dele']}
    docs={'Pack':lines(PACK[ch]),'Bank':lines(BANK[ch])}
    # quotes
    ok=0; tot=0; m_q=0
    for i,l in enumerate(L):
        a=re.match(r'^Q(\d+) · (Pack|Bank) line (\d+) · (idea "(.*)"|a scheme line of (.+?) · marks (.*))$',l)
        if not a: continue
        tot+=1; file,ln=a.group(2),int(a.group(3)); src=docs[file][ln-1]; good=False; why=''
        if a.group(5) is not None:
            b=re.match(r'^    (.+?) · marks ([\d.]+)(?: · also in (\d+) other sets)?$',L[i+1]); t=L[i+2][len('    TEXT: '):]
            R=by.get(b.group(1),[])
            if len(R)==1:
                r=R[0]; exp=ws(r['stem'])+((' — '+ws(r['options'])) if r['options'] else '')
                t=re.sub(r'\*\* \*\[instructor.s note: .*$','',t); t2=re.sub(r' \*\(figure in the paper: ask the instructor\)\*$','',t); g=re.search(r' \*\[note: given above this part in the paper: (.*)\]\*$',t2)
                gok=True
                if g: t2=t2[:g.start()]; gok=ws(g.group(1)) in (ws(LEAD.get(r['instance_id'],'')),ws(r['givens']))
                also=len({c['paper_id'] for c in v.copies[v.family(r)] if kind(c) in N.REG})-1 if kind(r) in N.REG else None
                idea_ok=F[v.family(r)]['idea']==a.group(5)
                parts=dict(text=ws(t2)==exp,data=gok,marks=abs(float(b.group(2))-v.marks(r))<1e-9,also=(b.group(3) is None or int(b.group(3))==also),idea=idea_ok,stands=ws(t.split(' *[note')[0])[:60] in ws(src))
                good=all(parts.values()); why=str({k:x for k,x in parts.items() if not x})
            else: why='label matches '+str(len(R))
        else:
            t=L[i+1][len('    TEXT: '):]; R=by.get(a.group(6),[])
            if len(R)==1:
                st=merged(v.scheme(R[0])[0]); 
                hit=[s for s in st if ws(Q.unnote(t)) in (ws(s['step_text']),ws(Q.unnote(ws(s['step_text']))))]
                good=any((s['marks'] if '+' in str(s['marks']) else num(s['marks']))==a.group(7) for s in hit); why=f'text hits {len(hit)}'
        ok+=good
        if not good: say('   NOT RIGHT',l[:160],why)
    print('  quotes right',ok,'of',tot)
    # numbers
    ok=tot=0
    for l in L:
        a=re.match(r'^N(\d+) · Pack line (\d+) · (.*)$',l)
        if not a: continue
        tot+=1; rest=a.group(3); val=None; exp=None
        q=re.match(r'^idea "(.*)" · (.+?): (.*)$',rest)
        if q:
            s=N.stats([x for x in live.values() if x['idea']==q.group(1)]); what=q.group(2); val=q.group(3)
            exp={'questions asked in regular board papers':str(s['n']),'years asked in':f"{len(s['years'])}: {', '.join(s['years'])}",'regular board papers that printed it':str(s['papers']),'marks in all, each question once':N.g(s['marks']),'questions printed in VI papers only':str(s['vi']),'questions of sample papers only':str(s['sqp'])}.get(what)
        elif rest.startswith('the whole chapter, '):
            y,what,val=re.match(r'^the whole chapter, (\d{4}) · (.+?): (.*)$',rest).groups(); P=N.mainp[y]
            T={d:collections.Counter() for d in (0,1)}
            for r in v.I:
                if r['paper_id'] in P and r['chapter']==ch and kind(r)=='MAIN':
                    T[1][r['side'] or '-']+=v.marks(r)
                    if not v.deleted(r): T[0][r['side'] or '-']+=v.marks(r)
            key={'average compulsory marks a main paper':'-','average marks on OR side A':'A','average marks on OR side B':'B'}.get(what)
            exp=str(len(P)) if what=='main papers' else f"{T[0][key]/len(P):.1f}"
            if exp!=val and what!='main papers': exp+=f" without the deleted-syllabus questions, {T[1][key]/len(P):.1f} with them"
        else:
            what,val=re.match(r'^the whole chapter · (.+?): (.*)$',rest).groups(); s=N.stats(live.values())
            rf=[f for f in F if f in RESF]
            exp={'questions asked in regular board papers':str(s['n']),'regular board papers that hold the chapter':str(s['papers']),'marks in all':N.g(s['marks']),'questions of VI papers only':str(s['vi']),'questions reserved or held (families)':str(len(rf)),'their copies across the sets':str(sum(len(v.copies[f]) for f in rf))}.get(what)
            t=re.match(r'^questions of the type "(.+)"$',what)
            if t:
                C=collections.Counter(max(x['marks']) for x in live.values() if x['reg'] and TW.get(x['o']['q_type'])==t.group(1))
                exp=f"{sum(C.values())} ({', '.join(f'{N.g(m)} m × {c}' for m,c in sorted(C.items()))})"
        good=exp==val; ok+=good
        if not good: say('   NOT RIGHT',l,'| vault:',exp)
    print('  numbers right',ok,'of',tot)
