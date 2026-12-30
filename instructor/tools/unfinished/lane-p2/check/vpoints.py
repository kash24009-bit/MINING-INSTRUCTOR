"""Point 3: every value-point block against the mining registry word for word; 'as under idea N' must point at the same words under an earlier idea."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check')
from chk import *; import packnums as N, points as P
def ws(t): return re.sub(r'\s+',' ',t or '').strip()
def canon(t): return re.sub(r'[^a-z0-9/]+',' ',(t or '').lower().replace('½','1/2')).strip()
tot=collections.Counter()
for ch in CHS:
    F=N.famdata(ch); live={f:x for f,x in F.items() if not x['dele']}; names={}; refs=[]
    for I in P.ideas(ch):
        FS=[x for x in live.values() if x['idea']==I['name']]
        codes=collections.defaultdict(list)
        for x in FS: codes[v.code_of(x['o'])].append(x)
        blocks=[]; on=False
        for n,l in I['L']:
            if l.startswith('3. **Value points:**'):
                on=True; t=l[len('3. **Value points:**'):].strip()
                if t: blocks.append((n,t))
            elif on and l.startswith('    - '): blocks.append((n,l[6:]))
            elif re.match(r'^\d+\. ',l): on=False
        for n,t in blocks:
            if t.startswith('all reserved'): tot['all reserved for mocks']+=1; continue
            m=re.match(r'^(.*): as under idea (\d+)\.?$',t)
            if m: refs.append((n,int(I['no']),m.group(1),int(m.group(2)))); name=m.group(1); rest=None
            else: name,_,rest=t.partition(': '); names[(int(I['no']),name)]=n
            hit=[c for c in v.reg if ws(v.reg[c]['name'])==ws(name) or canon(v.reg[c]['name'])==canon(name)]
            if not hit: tot['NAME NOT IN REGISTRY']+=1; say('  ',ch,n,t[:200]); continue
            here=[c for c in hit if c in codes]
            if not here: tot['PATTERN NOT IN THIS IDEA']+=1; say('   pattern not in the idea',ch,n,name)
            if rest is not None:
                full=any(canon(v.reg[c]['skeleton'])==canon(rest) for c in hit); tot['words equal the registry' if full else 'words differ from the registry']+=1
                if not full: say('   differs',ch,n,'\n      file:',t[:700],'\n      reg :',[v.reg[c]['skeleton'][:700] for c in hit])
            op=[x for c in here for x in codes[c] if not x['sec']]
            if here and not op: tot['pattern only kept questions have']+=1
    for n,no,name,to in refs:
        good=(to,name) in names and to<no; tot['reference right' if good else 'REFERENCE WRONG']+=1
        if not good: say('   reference',ch,n,name,to,[k for k in names if k[1]==name])
    print(ch,'references',len(refs))
print(dict(tot))
