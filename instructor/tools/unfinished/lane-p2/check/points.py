"""The other points of every idea: twists, not asked in, board's words, twin lineup, practice sets, lock list, patterns, 2027 watch."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check')
from chk import *; import packnums as N
bylabel=collections.defaultdict(list)
for r in v.I: bylabel[label(r)].append(r)
LAB=re.compile(r'(?:Board \d{4}(?: \(Term 2\))? · 65/[\w/]+ · Q\d+[AB]?(?:\([^)\s]+\))*(?: \(VI paper\))?|Compartment \d{4} · 65/[\w/]+ · Q\d+[AB]?(?:\([^)\s]+\))*(?: \(VI paper\))?|SQP \d{4}-\d\d · Q\d+[AB]?(?:\([^)\s]+\))*)')
def ideas(ch):
    out=[]; cur=None
    for n,l in enumerate(lines(PACK[ch]),1):
        h=re.match(r'^### (\d+)\. (.+)$',l)
        if h: cur=dict(no=h.group(1),name=h.group(2),L=[]); out.append(cur); continue
        if l.startswith('## '): cur=None
        if cur: cur['L'].append((n,l))
    return out
if __name__=='__main__':
    for ch in CHS:
        F=N.famdata(ch); live={f:x for f,x in F.items() if not x['dele']}
        print('== chapter',ch); heads=collections.Counter(); notasked=0; labs=0; badlab=0; labsec=0; otheridea=0
        for I in ideas(ch):
            FS={f:x for f,x in live.items() if x['idea']==I['name']}
            reg={f:x for f,x in FS.items() if x['reg']}
            ys={r['year'] for x in reg.values() for r in x['reg']}
            allT=collections.Counter(x['o']['q_type'] for x in reg.values()); opT=collections.Counter(x['o']['q_type'] for x in reg.values() if not x['sec'])
            tw=[]; pt=None
            for n,l in I['L']:
                p=re.match(r'^(\d+)\. \*\*(.+?):?\*\*',l)
                if p: pt=int(p.group(1)); heads[(pt,p.group(2))]+=1
                if pt==6 and p:
                    miss=re.findall(r'20\d\d',l); 
                    if sorted(miss)!=[y for y in N.YEARS if y not in ys]: say('  not asked in',n,l,'vault years',sorted(ys))
                    else: notasked+=1
                if pt==4 and not p and l.strip().startswith('- '): tw.append((n,l))
                for lab in LAB.findall(l):
                    labs+=1; R=bylabel.get(lab,[])
                    if len(R)!=1: badlab+=1; print('  label unknown',n,lab); continue
                    r=R[0]
                    if r['instance_id'] in SEC: labsec+=1; print('  SECRET LABEL line',n)
                    elif F.get(v.family(r),{}).get('idea')!=I['name']: otheridea+=1; say('  label of another idea',n,lab,'->',F.get(v.family(r),{}).get('idea'))
            c=[(re.match(r'\s+- (.+?) \((\d+)\)',l)) for n,l in tw]
            tot=sum(int(m.group(2)) for m in c if m)
            print('  idea',I['no'],'asked',len(reg),'of these kept',sum(x['sec'] for x in reg.values()),'| twists sum',tot,'| types all',dict(allT),'open',dict(opT),'| twist lines',[f"{m.group(1)[:26]}:{m.group(2)}" if m else '??' for m in c])
        print('  points used:',dict(heads)); print('  labels',labs,'unknown',badlab,'secret',labsec,'of another idea',otheridea,'| "not asked in" right',notasked)
