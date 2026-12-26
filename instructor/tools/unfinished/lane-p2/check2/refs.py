"""Every paper-and-question reference in the eight files (traps, notes, lines) that names a kept question: counts only."""
from chk import *
import quotes as Q
idx=collections.defaultdict(list)
for r in v.I:
    q=f"Q{r['q_no']}{r['side']}"; idx[(r['year'],r['paper_code'],r['exam'],q)].append(r)
by=collections.defaultdict(list)
for r in v.I: by[label(r)].append(r)
for ch in CHS:
    for name,p in (('Pack',PACK[ch]),('Bank',BANK[ch])):
        L=lines(p); cut=[i for i,l in enumerate(L) if l.startswith('## Reserved for mocks')] if name=='Bank' else [10**9]
        n=bad=unk=0; badl=[]
        for i,l in enumerate(L):
            if i>=cut[0] or l.startswith('**Reserved for mocks'): continue
            for m in re.finditer(r'(20\d\d)(?:C| main| MAIN| compt| COMPT| compartment| Compartment| VI)?\s*(?:\(VI\))?\s*(?:·\s*)?(65/[A-Z0-9/]+)\s*(?:·\s*)?Q\s?(\d+)\s?([AB]?)((?:\((?:[a-z]+|part \d)\))*)',l):
                y,pc,qn,sd,pt=m.groups(); n+=1
                rows=[r for r in v.I if r['year']==y and r['paper_code']==pc and str(int(r['q_no']))==str(int(qn)) and (not sd or r['side']==sd)]
                if pt:
                    a=''.join(re.findall(r'\(([a-z]+)\)',pt)); rr=[r for r in rows if r['part'].replace('(','').replace(')','')==a]; rows=rr or rows
                if not rows: unk+=1; continue
                if any(r['instance_id'] in SEC for r in rows): bad+=1; badl.append(i+1)
        print(ch,name,'references',n,'not found in the vault',unk,'name a kept question (or one of several rows it may mean)',bad,'->','PASS' if not bad else 'FAIL lines '+str(sorted(set(badl))[:30]))
# the notes file
b=[]
for r in NOTES:
    if r['key'] in SEC: b.append(r['kind'])
print('notes on kept questions:',collections.Counter(b))
