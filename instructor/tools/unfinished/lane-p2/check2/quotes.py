"""Step 1a: every question quote and every scheme line of Pack and Bank against the vault (my own reading of the files)."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check2')
from chk import *
import difflib
bylabel=collections.defaultdict(list)
for r in v.I: bylabel[label(r)].append(r)
def ws(t): return re.sub(r'\s+',' ',t or '').strip()
def unnote(t): return re.sub(r'\*\[note: (.*?)\]\*',lambda m:'('+m.group(1)+')',t)
def num(x): return f'{float(x):g}'
Q=re.compile(r'^(?P<lead>- \*\*|7\. \*\*Model question:\*\* |\s*- \*\*Model question.*?\*\* )?(?P<lab>(?:Board|Compartment|SQP) .+? · Q\d+[AB]?(?:\([^)\s]+\))*(?: \(VI paper\))?) \[(?P<m>[\d.]+)\]: (?P<t>.*)$')
S=re.compile(r'^    - (?P<t>.*) \*\*\[(?P<m>[^\]]*)\]\*\*$')
def expected(r):
    e=ws(r['stem'])
    if r['options']: e+=' — '+ws(r['options'])
    return e
def parse(path):
    """list of (line no, idea, label, marks, text, also, [scheme lines (line no, text, marks)], raw tail)"""
    out=[]; cur=None; idea=''
    for n,l in enumerate(lines(path),1):
        h=re.match(r'^##+ (\d+)\. (.+?)(?: \(§[^()]*\))?$',l)
        if h: idea=h.group(2); cur=None; continue
        if l.startswith('## '): idea=l; cur=None; continue
        m=re.match(r'^(- \*\*|7\. \*\*Model question:\*\* )(.*)$',l)
        q=None
        if m: q=re.match(r'^((?:Board|Compartment|SQP) .+?) \[([\d.]+)\]: (.*)$',m.group(2))
        if q:
            t=q.group(3); also=None; wn=None
            w=re.search(r" \*\[instructor's note: (.*?)\]\*",t)
            if w: wn=w.group(1); t=t[:w.start()]+t[w.end():]
            a=re.search(r'\*\* \(also in (\d+) other sets?\)$',t)
            if a: also=int(a.group(1)); t=t[:a.start()]
            elif t.endswith('**') and l.startswith('- **'): t=t[:-2]
            cur=dict(n=n,idea=idea,lab=q.group(1),m=q.group(2),t=t,also=also,s=[],lead=m.group(1),warn=wn); out.append(cur); continue
        s=S.match(l)
        if s and cur is not None: cur['s'].append((n,s.group('t'),s.group('m'))); continue
        if l.startswith('    ') and cur is not None: cur.setdefault('other',[]).append((n,l))
        elif not l.startswith('    '): cur=None
    return out
if __name__=='__main__':
    for ch in CHS:
        for name,p in (('Pack',PACK[ch]),('Bank',BANK[ch])):
            P=parse(p); c=collections.Counter(); bad=[]
            for q in P:
                R=[r for r in bylabel.get(q['lab'],[])]
                if len(R)!=1: c['label rows '+str(len(R))]+=1; bad.append((q['n'],q['lab'],'label matches',len(R))); 
                if not R: continue
                r=R[0]
                if r['instance_id'] in SEC: c['SECRET']+=1; print('SECRET LINE',ch,name,q['n']); continue
                t=q['t'].replace(' (scheme lines in the Bank)','')
                fig=False
                if t.endswith(' *(figure in the paper: ask the instructor)*'): fig=True; t=t[:-len(' *(figure in the paper: ask the instructor)*')]
                want=r['has_figure']=='y'
                c['figure flag '+('ok' if fig==want else 'DIFFERS')+(' (figure)' if want else '')]+=1
                if fig!=want: bad.append((q['n'],q['lab'],'figure flag in file',fig,'vault has_figure '+r['has_figure']))
                g=re.search(r' \*\[note: given above this part in the paper: (.*)\]\*$',t); gt=None
                if g: gt=g.group(1); t=t[:g.start()]
                e=expected(r)
                if ws(t)==e: c['text exact']+=1
                elif ws(unnote(t))==ws(e): c['text exact after note brackets']+=1
                else: c['TEXT DIFFERS']+=1; bad.append((q['n'],q['lab'],'text',ws(t),e))
                if gt is not None:
                    lead=ws(LEAD.get(r['instance_id'],''))
                    if lead and ws(gt)==lead: c['data line = cleaned text of the notes file']+=1
                    elif ws(gt)==ws(r['givens']): c['givens exact']+=1; 
                    else: c['GIVENS DIFFER']+=1; bad.append((q['n'],q['lab'],'givens',ws(gt),ws(r['givens'])))
                elif r['instance_id'] in LEAD: c['DATA LINE MISSING though in the notes file']+=1; bad.append((q['n'],q['lab'],'no data line; notes file has one','',''))
                if abs(float(q['m'])-v.marks(r))<1e-9: c['marks ok']+=1
                else: c['MARKS DIFFER']+=1; bad.append((q['n'],q['lab'],'marks',q['m'],v.marks(r)))
                if r['chapter']!=ch: c['OTHER CHAPTER']+=1; bad.append((q['n'],q['lab'],'chapter',r['chapter'],ch))
                if v.deleted(r): c['DELETED']+=1; bad.append((q['n'],q['lab'],'deleted syllabus row','',''))
                st,src=v.scheme(r)
                mg=[]          # neighbouring scheme lines with the same words are printed once with "a + b" marks
                for x in st:
                    if mg and ws(mg[-1]['step_text'])==ws(x['step_text']): mg[-1]=dict(mg[-1],marks=num(mg[-1]['marks'])+' + '+num(x['marks']) if '+' not in str(mg[-1]['marks']) else mg[-1]['marks']+' + '+num(x['marks']))
                    else: mg.append(dict(x))
                if len(mg)!=len(st): c['same lines printed once']+=len(st)-len(mg)
                st=mg
                if q['s']:
                    if len(q['s'])!=len(st): c['SCHEME LINE COUNT']+=1; bad.append((q['n'],q['lab'],'scheme lines',len(q['s']),len(st)))
                    for (n,t2,m2),s in zip(q['s'],st):
                        a=ws(t2); b=ws(s['step_text'])
                        if a==b: c['scheme exact']+=1
                        elif ws(unnote(a))==b: c['scheme exact after note brackets']+=1
                        else: c['SCHEME TEXT DIFFERS']+=1; bad.append((n,q['lab'],'scheme text',a,b))
                        if m2==(s['marks'] if '+' in str(s['marks']) else num(s['marks']) if s['marks'] not in ('',None) else ''): c['scheme marks ok']+=1
                        else: c['SCHEME MARKS DIFFER']+=1; bad.append((n,q['lab'],'scheme marks',m2,s['marks']))
                    c['scheme source '+src]+=1
                elif st: c['no scheme shown though vault has']+=1; bad.append((q['n'],q['lab'],'no scheme lines shown, vault has',len(st),''))
                if 'other' in q: c['other sub-lines']+=len(q['other'])
            print('==',ch,name,'quotes',len(P),dict(c))
            for b in bad[:60]: say('   ',*[str(x)[:420] for x in b])
