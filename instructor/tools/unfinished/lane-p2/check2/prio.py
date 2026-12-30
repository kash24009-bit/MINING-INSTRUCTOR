"""Priorities rows, twists, 'not asked in', practice sets, lock list and pattern lines against the vault."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check2')
from chk import *; import packnums as N
SHORT={'MCQ':'MCQ','AR':'A-R','NUM':'numerical','PRF':'prove','APP':'apply','CON':'explain'}
bylabel=collections.defaultdict(list)
for r in v.I: bylabel[label(r)].append(r)
def yrs(ys):
    ys=[int(y) for y in ys]
    if len(ys)>2 and ys==list(range(ys[0],ys[-1]+1)): return f'{ys[0]}–{ys[-1]}'
    return ', '.join(map(str,ys))
for ch in CHS:
    F=N.famdata(ch); live={f:x for f,x in F.items() if not x['dele']}
    L=lines(PACK[ch]); print('== chapter',ch); ok=0; prev=None; order_ok=True
    for n,l in enumerate(L,1):
        m=re.match(r'^\| (\d+) \| (.+?) \(§([\d.]+)\) \| ([\d.]+) \| (\d+)× in (\d+) papers? \| (.+?) \| (.+?) \| \*\*(\w+)\*\* \| (.+) \|$',l)
        if not m:
            if re.match(r'^\| \d+ \|',l): say('  row not read',n,l[:200])
            continue
        no,idea,sec,mk,asked,pp,ys,how,lev,ev=m.groups(); idea=idea.replace('\\|','|')
        idea=next((x['idea'] for x in live.values() if x['idea']==idea),idea)
        s=N.stats([x for x in live.values() if x['idea']==idea])
        T=collections.defaultdict(collections.Counter)
        for x in live.values():
            if x['idea']==idea and x['reg']: T[x['o']['q_type']][max(x['marks'])]+=1
        a=(N.g(s['marks']),str(s['n']),str(s['papers']))
        ty=sum(int(q) for q in re.findall(r'(\d+) [A-Za-z-]+',re.sub(r'\([^)]*\)','',how)))
        exp=sorted((sum(c.values()),k) for k,c in T.items())
        good=a==(mk,asked,pp) and yrs(s['years'])==ys and ty==s['n']
        if good: ok+=1
        else: say('  row',n,idea[:50],'file',(mk,asked,pp,ys,how),'vault',a,yrs(s['years']),exp)
        # per type counts
        want=collections.Counter({k:sum(c.values()) for k,c in T.items()})
        got=re.findall(r'(\d+) ([A-Za-z-]+(?: [a-z]+)*) \(([^)]*)\)',how)
        if sorted(int(q) for q,_,_ in got)!=sorted(want.values()): say('  types differ row',n,how,dict(want))
        for q,t,mm in got:
            k=[k for k,w in SHORT.items() if w==t]
            if not k: say('   type word unknown',t,n); continue
            top=T[k[0]].most_common(); mv=re.findall(r'[\d.]+',mm)
            if want[k[0]]!=int(q) or not mv or float(mv[0]) not in T[k[0]] or T[k[0]][float(mv[0])]<top[0][1]: say('   type line',n,t,q,mm,'vault',dict(T[k[0]]))
        if prev is not None and float(mk)>prev: order_ok=False
        prev=float(mk)
    print('  priorities rows equal',ok,'order by marks',order_ok)
