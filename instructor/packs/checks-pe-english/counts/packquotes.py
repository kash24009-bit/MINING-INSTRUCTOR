"""every line of a Pack that names its source: its words must stand in that source (question, options, scheme, figure, passage); 15 of them and 15 numbers are shown for a pair of eyes"""
import sys,re,glob,collections,random,os; sys.path[:0]=['instructor/tools','tools']
sys.argv=[sys.argv[0],sys.argv[1]]; exec(open('work/check/banks_md.py').read().split("if __name__=='__main__':")[0])
PAT=re.compile(r'(?:Board|Compartment) \d{4}(?: \(Term 2[^)]*\))? · [\w/]+ · Q\d+(?:\([ABivx]+\))?|Sample paper 2026-27 · Q\d+(?:\([ABivx]+\))?'); num_=re.compile(r'\d'); tot=collections.Counter(); bad=[]; good=[]
AR=collections.defaultdict(str); [AR.__setitem__(r['paper_id'],AR[r['paper_id']]+' '+r['extra']+' '+r['note']) for r in V.I if r['q_type']=='AR']
def vocab(k):
    R=Q[k]; t=' '.join(' '.join([r['stem'],r['options'],r['extra'] if r['q_type']=='AR' else '',AR[r['paper_id']] if r['q_type']=='AR' else '',FIG[r['instance_id']],V.case.get(r['case_id'],{}).get('context',''),' '.join(s['step_text']+' '+s['alt_accepted'] for s in V.steps(r))]) for r in R); return set(C.words(t)),re.sub(r'[^a-z0-9]','',C.fold(t))
VC={}
LAY=set('also paid any second choice first figure in the paper mark marks board compartment sample term short answer question questions explain define name assertion reason mcq case test purpose procedure asana benefits effects compare apply calculate draw make fixture read table extract model passage with part every free long none all or and of from bank its scheme line lines stand here list'.split())
PART=os.environ.get('PART','0/1').split('/')
for f in sorted(glob.glob(f'packs/{w}*Chapter Pack.md'))[int(PART[0])::int(PART[1])]:
    T=open(f).read().split('\n')
    for i,l in enumerate(T):
        L=list(dict.fromkeys(x for x in PAT.findall(l) if x in by))
        if not L or l.startswith('|') or 'in all' in l[:12]: continue
        body=l; block=[l]
        if 'Model question' in l or '**Model:**' in l:
            j=i+1
            while j<len(T) and T[j].startswith('    '): block.append(T[j]); j+=1
        body=' '.join(block); W=set(); B=''
        for x in L:
            if x not in VC: VC[x]=vocab(by[x])
            W|=VC[x][0]; B+=VC[x][1]; body=body.replace(x,' ')
        a=[y for y in C.words(re.sub(r'\*\*[^*]*\*\*',' ',body)) if len(y)>2 and y not in LAY and not C.near_word(y,W,B)]; tot['lines']+=1
        if a: tot['with a foreign word']+=1; bad.append((os.path.basename(f)[:34],L[0],a[:8],l[:140]))
        else: good.append((os.path.basename(f)[:34],l[:200]))
print(dict(tot)); print(collections.Counter(y for b in bad for y in b[2]).most_common(30)); [print(b) for b in bad[:12]]
