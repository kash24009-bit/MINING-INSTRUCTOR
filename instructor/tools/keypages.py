"""The KEYs of the prediction papers as they are printed: every word of every line against the board's own scheme pages
(text layer first, then the page read by tesseract). Words are masked, so nothing of a paper is told.

    python3 -I instructor/tools/keypages.py PHY|CHE|MAT <work folder outside the repo> [A|B|C|ABC|mocks] [show only lines with so many words missing]

What is left over is read by eye only by place: "th~~~~~~~" is the therefore sign, "(ours)" a word of ours, a single word a slip of the OCR.
Three or more missing words in one line are the sign of a line that is not the board's (30 Dec 2026: ten lines in Physics A and B, L-67)."""
import sys,re,os,csv,html,subprocess,collections,hashlib,difflib,concurrent.futures as cf; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); S=os.path.abspath(sys.argv[2]); sys.path[:0]=[R+'/instructor/tools',R+'/tools']; assert not S.startswith(R)
import schemecrop as sc,qrender,pymupdf,papers,mathtext,bank,mocks
os.environ['OMP_THREAD_LIMIT']='1'; os.makedirs(S+'/ocr',exist_ok=True)
sub=sys.argv[1]; which=sys.argv[3] if len(sys.argv)>3 else 'ABC'; v=papers.Vault(sub); T={r['topic_id']:r for r in csv.DictReader(open(f'{papers.PRED}/{papers.SUB[sub][0]}-topics.csv',encoding='utf-8'))}; pics=bank.pictures(sub)
W=lambda t:set(re.findall(r'[a-z]{4,}',re.sub(r'-\s*\n\s*','',t).lower().replace('ﬁ','fi').replace('ﬂ','fl').replace('ﬀ','ff').replace('ﬃ','ffi')))
OWN=set('another accepts board text dfrac frac left right mathrm times cdot theta alpha lambda rule sqrt'.split())
def ocr(j):
    f,p=j; o=f"{S}/ocr/{sub}-{hashlib.sha1(f.encode()).hexdigest()[:10]}-{p}"
    if not os.path.exists(o+'.txt'):
        d=pymupdf.open(f)
        if p<1 or p>len(d): return j,''
        d[p-1].get_pixmap(dpi=200,colorspace=pymupdf.csGRAY).save(o+'.png'); subprocess.run(['tesseract',o+'.png',o,'--psm','6','-l','eng'],capture_output=True,timeout=60); os.remove(o+'.png')
    return j,open(o+'.txt',encoding='utf-8',errors='replace').read()
near=lambda x,P: x in P or x.endswith('s') and x[:-1] in P or any(x in y for y in P)
jobs=[]; PRO={}
M=mocks.Mocks(sub) if which=='mocks' else None
if M: T=M.T
for a,places in ([(f'M{n}-',M.plans[n]) for n in M.papers] if M else [(a,papers.plan(sub,a)['places']) for a in which]):
    for q in places:
        us=[u for x in q['sides'].values() for u in x]; pg=set()
        for u in us:
            for s in v.scheme(v.by[u])[0]:
                o=sc.origin(sub,s) if s['provenance']!='INFERRED' else None
                if o and str(o.get('source_page','')).isdigit(): pg|={(sc.index()[sub][o['file_id']],int(o['source_page'])+d) for d in (-1,0,1)}
        k,_=papers.keybody(sub,'x',[q],v,T,pics); k=k.split('<div class="yours')[0]; k=re.sub(r'<span class="note[^"]*">.*?</span>',' ',k,flags=re.S); L=[]
        for m in re.finditer(r'<div class="(?:step[^"]*|alt)">(.*?)(?=<div class="(?:step|alt|or|sd|fig)|$)',k,re.S):
            x=re.sub(r'<div class="mk">.*?</div>','',m[1],flags=re.S); star='*' in re.sub(r'<[^>]+>','',m[1][m[1].rfind('class="mk"'):]) if 'class="mk"' in m[1] else False
            x=re.sub(r'<tex[^>]*>(.*?)</tex>',lambda t:' '+' '.join(re.findall(r'\\text\{([^{}]*)\}',t[1]))+' ',x,flags=re.S); w=[y for y in re.findall(r'[a-z]{4,}',html.unescape(re.sub(r'<[^>]+>',' ',x)).lower()) if y not in OWN]
            L.append((w,star,'alt' if m[0].startswith('<div class="alt') else 'line'))
        jobs.append((a,q['no'],pg,L)); PRO[(a,q['no'])]=(collections.Counter(s['provenance'].split(':')[0] for u in us for s in v.scheme(v.by[u])[0]),W(' '.join(s['step_text']+' '+s['alt_accepted'] for u in us for s in v.scheme(v.by[u])[0])),W(' '.join((v.by[u]['stem'] or '')+(v.by[u]['options'] or '') for u in us)))
def layer(j):
    f,p=j; d=pymupdf.open(f); return W(d[p-1].get_text()) if 1<=p<=len(d) else set()
allp=sorted({x for *_,pg,_ in jobs for x in pg}); TX={j:layer(j) for j in allp}; need=set(); 
for a,n,pg,L in jobs:
    P=set().union(*[TX[j] for j in pg]) if pg else set()
    if any(not near(x,P) for w,s,_ in L if not s for x in w): need|=pg
with cf.ThreadPoolExecutor(4) as ex: O=dict(ex.map(ocr,sorted(need)))
C=collections.Counter(); res={}
for a,n,pg,L in jobs:
    P=set().union(*[TX[j]|W(O.get(j,'')) for j in pg]) if pg else set()
    for i,(w,s,kd) in enumerate(L):
        if not w: C['formula only']+=1; continue
        if s or not pg: C['worked out / no page']+=1; continue
        m=[x for x in w if not near(x,P) and not difflib.get_close_matches(x,P,1,.75)]; C['every word on the board’s page' if not m else 'a word missing']+=1
        if m: res.setdefault((a,n),[]).append((i+1,kd,len(w),'missing:',' '.join(x[:2]+'~'*(len(x)-2)+('' if x in PRO[(a,n)][1] else '(ours)')+('(in the question)' if x in PRO[(a,n)][2] else '') for x in m)))
print(sub,which,'pages read by OCR',len(need),dict(C))
least=int(sys.argv[4]) if len(sys.argv)>4 else 1; few=0
for k,x in res.items():
    big=[y for y in x if len(y[4].split())>=least]; few+=len(x)-len(big)
    if big: print(f'{k[0]}{k[1]}',dict(PRO[k][0]),big)
if few: print('lines with fewer missing:',few)
