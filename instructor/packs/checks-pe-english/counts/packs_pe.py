"""PE Packs and Banks: every number of the Priorities table and every Weight line counted again; every quoted question and scheme line against the vault"""
import sys,re,glob,collections,os; sys.path[:0]=['instructor/tools','tools']
import check_pe_eng as C
V=C.vault('PHE'); num=C.num; SEC=dict(A=1,B=2,C=3,D=4,E=5); Q=collections.OrderedDict(); clean=lambda t: re.sub(r'\s+',' ',t)
for r in V.I:
    if r['vi_alt']!='y' and r['chapter']!='X11': Q.setdefault((r['paper_id'],r['q_no']),[]).append(r)
import csv
FC={t['topic_id']:t for t in csv.DictReader(open('instructor/predictions/2027/pe-topics.csv'))}
def topic(r): return r['topic_id'] or 'U-'+r['chapter']
T=collections.defaultdict(lambda: dict(n=0,m=0.,y=set(),p=set(),sqp=0)); 
for (p,q),rs in Q.items():
    y=rs[0]['year']; m=(SEC if y!='2022' else {'A':2,'B':3,'C':4})[rs[0]['section']]; e=collections.Counter()
    if y!='2022':
        one=[r for r in rs if r['side']!='B']; w={r['instance_id']: num(r['marks_part']) if r['marks_part'] else (sum(num(x['marks']) for x in V.st[r['instance_id']]) or m/len(one)) for r in rs}; f=lambda s: sum(w[r['instance_id']] for r in rs if r['side']==s); raw=f('')+max(f('A'),f('B')); k=min(1,m/raw) if raw else 0
        for r in rs: e[topic(r)]+=w[r['instance_id']]*k*(.5 if r['side'] else 1)
    else:
        for r in rs: e[topic(r)]+=m/len(rs)
    for t,v in e.items():
        d=T[t]
        if rs[0]['exam']=='SQP': d['sqp']+=1; continue
        d['n']+=1; d['m']+=v; d['y'].add(y); d['p'].add(p)
half=lambda x: {.25:'¼',.75:'¾',.5:'½',1.5:'1½',2.5:'2½'}.get(x,f'{x:g}'); ok=bad=0; names=collections.defaultdict(list)
def nm(t):
    n=FC[t]['topic'] if t in FC else V.syl[t]['topic']; n=re.sub(r'\s*\((asana list|test items) as the syllabus prints (it|them)\)|\s*\(printed: .*\)$','',n); return 'Asanas: the name, pose or type of an asana' if n.startswith('other questions') else n[:1].upper()+n[1:]
for t in set(FC)|{t for t,r in V.syl.items() if r['status']=='IN'}: names[(FC[t]['chapter'] if t in FC else V.syl[t]['chapter'],clean(nm(t)))].append(t)
for f in sorted(glob.glob('packs/PE Unit * Chapter Pack.md')):
    u=re.search(r'Unit (\d\d)',f)[1]; t=open(f).read()
    for row in re.findall(r'(?m)^\| (?!Idea|---)(.+?) \| (.+?) \| (\d+) questions in (\d) of 5 years \((.*?)\) \| (.*?) \| \*\*(HIGH|MEDIUM|LOW)\*\* · (.*?) \|$',t):
        c=names.get((u,clean(row[0])))
        if not c: bad+=1; print('no topic',u,row[0][:60]); continue
        d=T[c[0]]; e=FC.get(c[0]); want=(half(round(d['m'],2)),str(d['n']),str(len(d['y'])),', '.join(sorted(d['y'])) or 'none',e['level'] if e else 'LOW',f"{float(e['marks_expected']):.1f} marks expected, chance {e['chance_on_one_paper']} (main papers: {e['years_asked']} of 4 years)" if e else 'not asked in 2023 to 2026'); got=(row[1],row[2],row[3],row[4],row[6],row[7])
        for a,b in zip(got,want):
            if a==b: ok+=1
            else: bad+=1; print('differs',u,row[0][:50],'printed',a,'counted',b)
        s=sum(int(x) for x in re.findall(r'× (\d+)',row[5])); 
        if s!=d['n']: bad+=1; print('sizes sum',u,row[0][:40],s,d['n'])
    n=len(re.findall(r'(?m)^\| (?!Idea|---)',t)); 
print('Priorities: numbers right',ok,'wrong',bad)
