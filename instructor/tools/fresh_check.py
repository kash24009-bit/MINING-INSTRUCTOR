"""A second pair of eyes on all 37 Packs and Banks. Own parsing, own counting; the vault is only read. Prints counts, and for a miss the label, never a reserved or held question."""
import sys,re,os,csv,glob,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import milib
NAMES={'Physics':'PHY','Chemistry':'CHE','Maths':'MAT'}
def fl(s):
    for c in ('marks','award','marks_awarded','step_marks','mark'):
        if isinstance(s,dict) and s.get(c) not in (None,''):
            try: return float(s[c])
            except: return None
    return None
n=lambda s: re.sub(r'[^a-z0-9]','',re.sub(r'\*\[note:.*?\]\*','',s).lower())
res=collections.defaultdict(set); held=collections.defaultdict(set)
for r in csv.DictReader(open('instructor/ledgers/reserve.csv',encoding='utf-8')): res[r['subject']].add(r['uid'])
for r in csv.DictReader(open('instructor/ledgers/held-2027.csv',encoding='utf-8')): held[r['subject']].add(r['uid'])
tot=collections.Counter(); bad=[]
only=sys.argv[1:] 
for subj,sub in NAMES.items():
    V=milib.Vault(sub); lab=collections.defaultdict(list); hay=collections.defaultdict(str); sch=collections.defaultdict(str)
    for r in V.I:
        L=re.sub(r'\(d(\d)\)',r' (part \1)',milib.label(r)); lab[L].append(r); k=(r['paper_id'],r['q_no']); hay[k]+=' '.join(str(r[c]) for c in ('stem','options','givens','unknown','note','extra') if r.get(c))+' '
        c=V.cases.get(r.get('case_id')) if r.get('case_id') else None
        if c: hay[k]+=' '.join(map(str,c.values())) if isinstance(c,dict) else str(c)
        s,_=V.scheme(r); sch[k]+=' '.join(' '.join(map(str,x.values())) if isinstance(x,dict) else str(x) for x in s)+' '
    H={k:n(v) for k,v in hay.items()}; S={k:n(v) for k,v in sch.items()}
    ALLS='#'.join(S.values()); ALLH='#'.join(H.values())
    fam=collections.defaultdict(set)
    for r in V.I: fam[V.family(r)].add((r['paper_id'],r['q_no']))
    for f in sorted(glob.glob(f'packs/{subj} Ch * Chapter *.md')):
        ch=re.search(r'Ch (\d+)',f).group(1); c=collections.Counter(); cur=None
        for line in open(f,encoding='utf-8'):
            if 'Bank' in f and line.startswith('## Reserved'): break
            m=re.match(r'\s*(?:- \*\*|7\. \*\*Model question:\*\* |- |)((?:Board|SQP|Compartment) \d{4}[^\[\]]*?Q\d+[AB]?(?:\([^)]*\))*(?: \(part \d\))?(?: \(VI paper\))?) \[([\d.]+|part marks not printed|marks not printed)[^\]]*\]: (.*)',line)
            if m:
                L,tx=m.group(1).strip(),m.group(3); mk=float(m.group(2)) if m.group(2)[0].isdigit() else None; rows=lab.get(L); c['q']+=1
                if not rows: c['label not found']+=1; bad.append((f,L,'label')); cur=None; continue
                r=rows[0]; cur=r; k=(r['paper_id'],r['q_no'])
                if r['instance_id'] in res[sub] or r['instance_id'] in held[sub]: c['SECRET']+=1; bad.append((f,'(a kept question)','SECRET'))
                if V.deleted(r): c['deleted']+=1; bad.append((f,L,'deleted'))
                vm=[]
                for x in rows:
                    for v in (x['marks_part'],x['q_marks_printed']):
                        try: vm.append(float(v))
                        except: pass
                    st,_=V.scheme(x); g=[fl(s) for s in st]; vm.append(sum(z for z in g if z is not None))
                if mk is None: c['no printed mark']+=1
                elif not any(abs(v-mk)<.01 for v in vm): c['marks differ']+=1; bad.append((f,L,f"marks: {mk} vault {vm}"))
                tx=tx.replace('(scheme lines in the Bank)','').replace('*[ask the instructor for the figure]*',''); tx=re.sub(r'\*\*( \(also in .*)?$','',tx.rstrip()); tx=re.sub(r'\*\(.*?\)\*|\*\[.*?\]\*','|',tx)
                for p in re.split(r'\.\.\.|…| — |\||\*\*|(?<=\s)[A-D]\) ',tx):
                    q=n(p)
                    if len(q)>=12:
                        c['pieces']+=1
                        if q not in H[k] and not any(q in H[z] for z in fam[V.family(r)]): w2='words stand in the vault under another question' if q in ALLH else 'words not in the vault'; c[w2]+=1; bad.append((f,L,w2+': '+p.strip()[:110]))
                continue
            m=re.match(r'    - (.*?)\s*\*\*\[([\d.]+)\]\*\*\s*$',line)
            if m and cur is not None:
                k=(cur['paper_id'],cur['q_no'])
                for p in re.split(r'\*\[note:.*?\]\*|\.\.\.|…',m.group(1)):
                    q=n(p)
                    if len(q)>=12:
                        c['scheme pieces']+=1
                        if q not in S[k] and not any(q in S[z] for z in fam[V.family(cur)]): w2='scheme line stands in the vault under another question' if q in ALLS else 'scheme line not in the vault in these words'; c[w2]+=1; bad.append((f,milib.label(cur),w2+': '+p.strip()[:110]))
            elif line.startswith('#') or line.startswith('**') : cur=None
        tot+=c; w={k:v for k,v in c.items() if k not in('q','pieces','scheme pieces')}
        if w or '-v' in only: print(os.path.basename(f)[:34],dict(c))
print('ALL',dict(tot)); print()
seen=collections.Counter()
for f,L,w in bad:
    t=w.split(':')[0]; seen[t]+=1
    if seen[t]<=12: print(os.path.basename(f)[:26],'|',L,'|',w)
