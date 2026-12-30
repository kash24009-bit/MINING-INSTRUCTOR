"""Step 1b: every weight line, year table, total, type table and Priorities row recomputed from the vault with my own idea map."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check2')
from chk import *; import rules
REG=('MAIN','COMPT')
def g(x): return f'{x:g}'
regpapers={r['paper_id'] for r in v.I if kind(r) in REG}
mainp=collections.defaultdict(set)
for r in v.I:
    if kind(r)=='MAIN': mainp[r['year']].add(r['paper_id'])
YEARS=sorted({r['year'] for r in v.I if kind(r) in REG})
def famdata(ch):
    m,_=rules.idea_of(ch); F={}
    for f,idea in m.items():
        cop=v.copies[f]; reg=[r for r in cop if kind(r) in REG]; vi=[r for r in cop if kind(r)=='VI']; sq=[r for r in cop if kind(r)=='SQP']
        o=v.by[f]
        ms={v.marks(r) for r in reg} or {v.marks(r) for r in cop}
        F[f]=dict(idea=idea,reg=reg,vi=vi,sqp=sq,o=o,marks=ms,dele=v.deleted(o),sec=f in SECF,ch={r['chapter'] for r in cop})
    return F
def stats(FS):
    A=[x for x in FS if x['reg']]
    return dict(n=len(A),years=sorted({r['year'] for x in A for r in x['reg']}),papers=len({r['paper_id'] for x in A for r in x['reg']}),marks=sum(max(x['marks']) for x in A),marks_lo=sum(min(x['marks']) for x in A),vi=sum(1 for x in FS if not x['reg'] and x['vi']),sqp=sum(1 for x in FS if not x['reg'] and not x['vi'] and x['sqp']))
if __name__=='__main__':
    print('regular papers',len(regpapers),'years',YEARS,{y:len(p) for y,p in mainp.items()})
    for ch in CHS:
        F=famdata(ch); live={f:x for f,x in F.items() if not x['dele']}
        print('== chapter',ch,'families',len(F),'deleted',len(F)-len(live),'families with differing marks among regular copies',sum(len(x['marks'])>1 for x in live.values()),'copies in another chapter',sum(len(x['ch'])>1 for x in live.values()))
        L=lines(PACK[ch]); idea=None; ok=bad=0
        for n,l in enumerate(L,1):
            h=re.match(r'^### \d+\. (.+)$',l)
            if h: idea=h.group(1)
            w=re.match(r'1\. \*\*Weight:\*\* (.*)$',l)
            if w:
                s=stats([x for x in live.values() if x['idea']==idea]); t=w.group(1)
                exp=f"asked {s['n']} time{'s' if s['n']!=1 else ''} in {len(s['years'])} of {len(YEARS)} mined years ({', '.join(s['years'])}), in {s['papers']} of {len(regpapers)} papers, {g(s['marks'])} mark{'s' if s['marks']!=1 else ''} in all"
                if s['vi']: exp+=f"; VI papers only: {s['vi']}"
                if s['sqp']: exp+=f"; sample papers: {s['sqp']}"
                exp+='.'
                if t==exp: ok+=1
                else: bad+=1; say('  line',n,idea[:60],'\n     file :',t,'\n     vault:',exp)
        print('  weight lines equal',ok,'not equal',bad)
        # year table
        for n,l in enumerate(L,1):
            y=re.match(r'\| (20\d\d) \| (\d+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|$',l)
            if y:
                yr=y.group(1); P=mainp[yr]; tot=collections.Counter()
                for r in v.I:
                    if r['paper_id'] in P and r['chapter']==ch and kind(r)=='MAIN' and not v.deleted(r): tot[r['side'] or '-']+=v.marks(r)
                exp=(str(len(P)),*(f"{tot[k]/len(P):.1f}" for k in ('-','A','B')))
                print('  year',yr,'file',y.groups()[1:],'vault',exp,{k:round(x/len(P),3) for k,x in tot.items()},'OK' if exp==y.groups()[1:] else 'DIFFERS')
        s=stats(live.values()); 
        for n,l in enumerate(L,1):
            if l.startswith('**In all:**'): print('  file:',l); print('  vault: asked',s['n'],'years',s['years'],'papers',s['papers'],'marks',s['marks'],'VI only',s['vi'],'SQP only',s['sqp'])
            if l.startswith('**Most-asked question types'): print('  file:',l); print('  vault:',collections.Counter(x['o']['q_type'] for x in live.values() if x['reg']).most_common())
            if l.startswith('**Most-asked ideas'): 
                say('  file:',l); C=collections.Counter(x['idea'] for x in live.values() if x['reg']); say('  vault:',[(a[:50],b) for a,b in C.most_common(9)])
            if l.startswith('**Reserved for mocks'):
                print('  file:',l[:140]); 
                rf=[x for x in F.values() if x['o']['instance_id'] in RESF]; hf=[x for x in F.values() if x['o']['instance_id'] in HELDF]
                print('  vault: reserved families',len(rf),'copies',sum(len(x['reg'])+len(x['vi'])+len(x['sqp']) for x in rf),'reserved uids of the chapter',sum(1 for u in RES if v.by[u]['chapter']==ch),'| held families',len(hf),'copies',sum(len(x['reg'])+len(x['vi'])+len(x['sqp']) for x in hf), '| reserved but deleted syllabus',sum(x['dele'] for x in rf))
        # type table
        T=collections.defaultdict(collections.Counter)
        for x in live.values():
            if x['reg']: T[x['o']['q_type']][max(x['marks'])]+=1
        from milib import TYPE_WORDS as TW0
        TYPE_WORDS={**TW0,'CON':'explain or give reason','PRF':'proof'}
        for n,l in enumerate(L,1):
            t=re.match(r'\| ([a-zA-Z/() ,-]+) \| (\d+) \| (\d.* m × .+) \|$',l)
            if t:
                code=[k for k in T if TYPE_WORDS.get(k,k).startswith(t.group(1)) or t.group(1)==TYPE_WORDS.get(k,k)]
                e=T[code[0]] if code else {}
                es=', '.join(f'{g(m)} m × {c}' for m,c in sorted(e.items())); et=sum(e.values()) if e else 0
                print('  type line',n,t.group(1),t.group(2),'|',t.group(3),'->','OK' if (str(et),es)==(t.group(2),t.group(3)) else f'DIFFERS vault {code} {et} {es}')
        print('  types in vault:',{TYPE_WORDS.get(k,k)[:14]:sum(c.values()) for k,c in T.items()})
