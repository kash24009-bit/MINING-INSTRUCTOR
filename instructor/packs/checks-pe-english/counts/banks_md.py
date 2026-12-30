"""every question of every Chapter Bank (PE or English) against the vault: its words, its scheme lines, its marks; every quoted source of the Packs"""
import sys,re,glob,collections,os; sys.path[:0]=['instructor/tools','tools']
import check_pe_eng as C
sub,w={'pe':('PHE','PE Unit'),'eng':('ENG','English')}[sys.argv[1]]; V=C.vault(sub); num=C.num; FIG=collections.defaultdict(str); [FIG.__setitem__(x['instance_id'],FIG[x['instance_id']]+' '+x['description']) for x in C.mi.load_table(sub,'l1/FIGURES.csv')]; FR=C.FR; by={}
Q=collections.OrderedDict()
for r in V.I:
    if r['vi_alt']!='y': Q.setdefault((r['paper_id'],int(r['q_no']),r['side'] if sub=='ENG' else '',r['part'].lower() if sub=='ENG' and int(r['q_no']) in (10,11) else ''),[]).append(r)
def lab(k):
    r=Q[k][0]
    if r['exam']=='SQP': return f"Sample paper 2026-27 · Q{k[1]}"+(f'({k[2]})' if k[2] else '')+(f'({k[3]})' if k[3] else '')
    if sub=='PHE' and r['year']=='2022': return f"Board 2022 (Term 2{', compartment' if 'C' in r['paper_id'].split('-')[1] else ''}) · 75 · Q{k[1]}"
    return f"{'Compartment' if r['exam']=='COMPT' else 'Board'} {r['year']} · {r['paper_code']} · Q{k[1]}"+(f'({k[2]})' if k[2] else '')+(f'({k[3]})' if k[3] else '')
for k in Q: by[lab(k)]=k
if __name__=='__main__':
    tot=collections.Counter(); show=[]
    for f in sorted(glob.glob(f'packs/{w}*Chapter Bank.md')):
        t=open(f).read(); it=re.split(r'(?m)^\*\*(?=(?:Board|Compartment|Sample paper) )',t)[1:]
        for x in it:
            h,_,body=x.partition('\n'); l=re.match(r'(.*?) · [\d½¼¾]+ marks?',h); k=by.get(l[1]) if l else None; tot['items']+=1
            if not k: tot['label unknown']+=1; show.append(('label',os.path.basename(f)[:20],h[:90])); continue
            body=re.split(r'(?m)^## ',body)[0]; R=Q[k]; KW=C.words(body); S=set(KW); big=re.sub(r'[^a-z0-9]','',C.fold(body))
            q=[y for r in R for y in C.words(re.sub(r'(Attempt|Answer) any (one )?(of the )?(two|following)[^.:]*[.:]',' ',C.bare(r['stem']),flags=re.I)+' '+C.bare(r['options'])) if not C.near_word(y,S,big)]; st=[s for r in R for s in V.steps(r)]
            def outside(t):
                o,d=[],0
                for c in t:
                    if c in '([': d+=1
                    if d==0: o.append(c)
                    if c in ')]' and d: d-=1
                return ''.join(o)
            a=[y for s in st for y in C.words(outside(s['step_text'])) if y not in('ans','step','marks','mark') and not C.near_word(y,S,big)]; mk=sum(C.val(m) or 0 for m in re.findall(r'\*\*\[([\d½¼¾]+)\]\*\*',body)); vm=sum(num(s['marks']) for s in st)
            allv=' '.join(r['stem']+' '+r['options']+' '+r['extra']+' '+V.case.get(r['case_id'],{}).get('context','') for r in R)+' '.join(FIG[r['instance_id']] for r in R)+' '.join(s['step_text']+' '+s['alt_accepted'] for s in st); AV=set(C.words(allv)); ab=re.sub(r'[^a-z0-9]','',C.fold(allv)); body2=re.sub(r'Also paid|Passage or picture in short \(read it in the paper\)|Passage in short|In short:|\\((?:i|ii|iii|iv|v|vi|vii|viii|ix|x)\\)|second choice|Figure:|\n- \*Note: [^\n]*',' ',body); alien=[y for y in C.words(body2) if len(y)>2 and not C.near_word(y,AV,ab)]
            tot['question lost words']+=bool(q); tot['answer lost words']+=bool(a); tot['marks differ']+=abs(mk-vm)>1e-6; tot['words not in the vault']+=bool(alien)
            if q or a or abs(mk-vm)>1e-6 or alien: show.append((l[1],'lost',q[:6],a[:6],'marks',mk,vm,'alien',alien[:14]))
    print(dict(tot)); al=collections.Counter(y for s in show if len(s)>8 for y in s[8]); print('alien words',al.most_common(40)); 
    for s in [x for x in show if x[0]=='label' or x[3] or x[2] or abs(x[5]-x[6])>1e-6 or x[8]][:int(sys.argv[2]) if len(sys.argv)>2 else 12]: print(s)
