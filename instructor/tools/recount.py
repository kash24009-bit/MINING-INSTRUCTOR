"""Recounts every Weight line of the 37 Packs from the vault with code of its own, never pack.py's:  python3 -I instructor/tools/recount.py PHY
An idea is known by its codes (instructor/packs/<SUB>-CH<nn>-ideas.csv); ideas that share a code with another are left out and counted. Prints counts only.
30 Dec 2026: 540 of 736 ideas recounted (questions, papers, years, marks, VI only, sample papers), none differs."""
import sys,os,re,csv,collections; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'; os.chdir(R); sys.path[:0]=[R+'instructor/tools',R+'tools']
from milib import Vault,is_vi
N={'PHY':('Physics',14),'CHE':('Chemistry',10),'MAT':('Maths',13)}; sub=sys.argv[1]; v=Vault(sub)
fam=collections.defaultdict(list)
for r in v.I: fam[v.family(r)].append(r)
def board(r): return r['exam']!='SQP' and not r['paper_id'].startswith('SQP') and not is_vi(r)
T=collections.Counter(); bad=[]
for c in range(1,N[sub][1]+1):
    ch=f'{c:02d}'; I=list(csv.DictReader(open(f'instructor/packs/{sub}-CH{ch}-ideas.csv',encoding='utf-8'))); own=collections.Counter(x for i in I for x in i['codes'].split())
    t=open(f'packs/{N[sub][0]} Ch {ch} Chapter Pack.md',encoding='utf-8').read(); W=dict(re.findall(r'(?m)^### \d+\. (.+)\n\n(1\. \*\*Weight:\*\* .+)$',t))
    by=collections.defaultdict(list)
    for f,rows in fam.items():
        o=v.by.get(f) or rows[0]
        if o.get('vi_alt')=='y' or v.deleted(o) or v.syl.get(o['topic_id'],{}).get('chapter')!=ch: continue
        by[v.code_of(o)].append((o,rows))
    for i in I:
        T['ideas']+=1; cs=i['codes'].split(); w=W.get(i['idea'])
        if w is None: bad.append((ch,i['idea'],'no Weight line')); continue
        if not cs or any(own[x]>1 for x in cs): T['shares a kind, not recounted']+=1; continue
        q=0;ps=set();ys=set();mk=0;vi=0;sq=0
        for x in cs:
            for o,rows in by.get(x,[]):
                b=[r for r in rows if board(r)]
                if b: q+=1; ps|={r['paper_id'] for r in b}; ys|={r['year'] for r in b}; mk+=v.marks(o) or next((v.marks(r) for r in b if v.marks(r)),0) or 0
                elif any(is_vi(r) for r in rows): vi+=1
                else: sq+=1
        m=re.match(r'1\. \*\*Weight:\*\* (\d+)× in (\d+) of \d+ papers, (\d+) of \d+ years \(.*?\), ([\d.]+) marks?(?:; VI papers only (\d+))?(?:; sample papers (\d+))?\.',w)
        got=(int(m[1]),int(m[2]),int(m[3]),float(m[4]),int(m[5] or 0),int(m[6] or 0)) if m else (0,0,0,0.0,int((re.search(r'VI papers only (\d+)',w) or [0,0])[1]),int((re.search(r'sample papers (\d+)',w) or [0,0])[1]))
        me=(q,len(ps),len(ys),round(mk,1),vi,sq); T['recounted']+=1
        if tuple(got)!=me: T['differ']+=1; bad.append((ch,i['idea'][:40],got,me))
print(sub,dict(T))
for b in bad[:12]: print('  ',b)
