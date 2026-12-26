"""is the last printed line of every used question in its picture? the vault's last six words (question or last option) against the OCR of the finished PDF; counts for papers and mocks, places for the banks"""
import sys,re,difflib,collections; sys.path[:0]=['instructor/tools','tools']
import check_pe_eng as C
def run(sub):
    V=C.vault(sub); S=C.sets(sub); w='PE' if sub=='PHE' else 'English'; import json; J=json.load(open('work/check/ocr.json')); order={u:str(i) for i,u in enumerate(C.bank_order(sub),1)}; out=collections.Counter(); show=[]
    for n,L in S.items():
        f=C.bankpdf(sub) if n=='Bank' else C.path(f'{"Prediction paper" if n[0]=="P" else "Mock"} {w} {n.split()[1]}'); T=C.cached(f)
        if T is None: out[n,'not read yet']+=1; continue
        for p,u in L:
            t=T.get(order[u] if n=='Bank' else p); 
            if t is None: out[n,'typed']+=1; continue
            O=C.words(t); OS=set(O); big=re.sub(r'[^a-z0-9]','',C.fold(t)); parts=[]
            for r in V.rows(u): parts.append(C.words(re.sub(r'(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]','',C.bare(r['stem']),flags=re.I)+' '+C.bare(r['options'])))
            bad=0
            for z in parts:
                e=z[-6:]; m=[x for x in e if not C.near_word(x,OS,big)]
                if len(m)>=2 and len(m)>=.5*len(e): bad+=1
            out[n,'read']+=1
            if bad: out[n,'an ending not found']+=1; show.append((n,p if n!='Bank' else order[u],u if n=='Bank' else '',bad,len(parts)))
    print(w,{f'{a} {b}':v for (a,b),v in sorted(out.items())}); [print('  ',x) for x in show if x[0]=='Bank']; print('   papers and mocks, places:',[(x[0],x[1],x[3]) for x in show if x[0]!='Bank'])
for s in sys.argv[1:]: run({'pe':'PHE','eng':'ENG'}[s])
