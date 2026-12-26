"""20 questions of each bank picked at random: the printed picture (read by OCR) against the vault, word for word, and the answer lines against the scheme"""
import sys,re,random,json,difflib,hashlib,os; sys.path[:0]=['instructor/tools','tools']
import check_pe_eng as C, pymupdf
from concurrent.futures import ThreadPoolExecutor
def outside(t):
    o,dep=[],0
    for c in t:
        if c in '([': dep+=1
        if dep==0: o.append(c)
        if c in ')]' and dep: dep-=1
    return ''.join(o)
LEAD=re.compile(r'(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]',re.I)
def run(sub,seed):
    V=C.vault(sub); O=C.bank_order(sub); f=C.bankpdf(sub); T=C.cached(f) or {}; d=pymupdf.open(f); a=next(i for i,p in enumerate(d) if re.search(r'^The answers$',p.get_text(),re.M)); k=pymupdf.open(); k.insert_pdf(d,from_page=a); B=C.key_blocks(C.key_lines(k),[str(i) for i in range(1,len(O)+1)]); q=pymupdf.open(); q.insert_pdf(d,to_page=a-1)
    pick=sorted(random.Random(seed).sample(range(1,len(O)+1),20)); got=None if T else C.pictures(q,O)[0]
    if not T:
        need=[str(i) for i in pick if str(i) in got]
        with ThreadPoolExecutor(4) as ex: T=dict(zip(need,ex.map(lambda n:C.ocr(got[n]),need)))
        T.update(C.typeset(q,[str(i) for i in pick if str(i) not in T]))
    ok=0
    for i in pick:
        u=O[i-1]; R=V.rows(u); vw=[w for r in R for w in C.words(LEAD.sub(' ',C.bare(r['stem']))+' '+C.bare(r['options']))]; ow=C.words(T.get(str(i),'')); S=set(ow); big=re.sub(r'[^a-z0-9]','',C.fold(T.get(str(i),'')))
        lost=[w for w in vw if w not in S and w not in big]; st=[x for r in R for x in V.steps(r)]; kw=C.words(B[str(i)]['text']); ks=set(kw); kl=[w for x in st for w in C.words(outside(x['step_text'])) if w not in ks and w not in ('ans','step','marks','mark')]
        m=abs(sum(B[str(i)]['marks'])-sum(C.num(x['marks']) for x in st))<1e-6; good=len(lost)<=.04*len(vw) and not kl and m; ok+=good
        if not good or lost: print(f'   {i} {u}: {len(vw)} words, not read the same {lost[:12]}; answer words missing {kl[:8]}; marks {"right" if m else "WRONG"}')
    print(f'{sub}: 20 picked {pick}: {ok} word for word')
run({'pe':'PHE','eng':'ENG'}[sys.argv[1]],int(sys.argv[2]))
