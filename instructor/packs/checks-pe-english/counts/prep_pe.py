import sys,re,json,csv,os; sys.path[:0]=['instructor/tools','tools']
import check_pe_eng as C
V=C.vault('PHE'); P=json.load(open('instructor/predictions/2027/pe-plan.json')); O=json.load(open('/tmp/claude-0/s/267858189042/scratchpad/pe-plan-before.json')); D='instructor/packs/checks-pe-english/'
import subprocess
def blocks(f): t=open(f).read(); return {m[1]:m[0] for m in re.finditer(r'(?ms)^===== (\S+) .*?(?=^===== |\Z)',t)}
out=[]
for p in 'AB':
    B=blocks(f'work/check/side Prediction paper PE {p}.txt')
    for i,(a,b) in enumerate(zip(O['papers'][p],P['papers'][p]),1):
        if a!=b: out.append(f'PAPER {p} '+B[str(i)])
open('work/check/SECRET changed PE.txt','w').write('\n'.join(out)); print(len(out),'changed places,',len('\n'.join(out))//1000,'kB')
ix={r['part']:(r['uid'],r['instance']) for r in csv.DictReader(open(D+'SECRET-parts-PE.csv'))}; place={}
for p in 'AB':
    for i,u in enumerate(P['papers'][p],1): place[u]=(f'Prediction paper PE {p}',str(i))
for m,pid in P['mocks'].items():
    for r in V.I:
        if r['paper_id']==pid: place[f"{pid}-Q{int(r['q_no']):02d}"]=(f'Mock PE {m}',r['q_no'])
S={n:blocks(f'work/check/side {n}.txt') for n in {v[0] for v in place.values()} if os.path.exists(f'work/check/side {n}.txt')}; n=0; o=[]
for l in open(D+'SECRET-relations-PE.txt'):
    if not l.startswith('X '): continue
    z=[t.strip() for t in l[2:].split('|')]; u,i=ix[z[0]]; r=V.by[i]
    if u in place: w,q=place[u]; body=S[w][q]
    elif u in P['bank']: w,q='the bank',''; body='\n'.join(f"{x['part']} {x['stem']} || {x['options']}\n   KEY: "+' ; '.join(s['step_text'] for s in V.steps(x)) for x in V.rows(u))
    else: continue
    n+=1; o.append(f"### doubt {n} | {i} | {w} question {q}, part {r['part'] or '-'} {r['side']} | reader: {z[1]}: {' | '.join(z[2:])}\n{body}")
open('work/check/SECRET doubts PE.txt','w').write('\n'.join(o)); print(n,'doubts to verify,',len('\n'.join(o))//1000,'kB')
