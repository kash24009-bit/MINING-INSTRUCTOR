"""what a fresh reader needs for the English papers: questions 1 to 6 with their KEYs, the swapped places, the doubted answers of the mocks"""
import sys,re,json,csv,os,collections; sys.path[:0]=['instructor/tools','tools']
import check_pe_eng as C
V=C.vault('ENG'); P=json.load(open('instructor/predictions/2027/eng-plan.json')); O=json.load(open('/tmp/claude-0/s/267858189042/scratchpad/eng-plan-before.json')); D='instructor/packs/checks-pe-english/'
def blocks(n): t=open(f'work/check/side {n}.txt').read(); return collections.OrderedDict((m[1],m[0]) for m in re.finditer(r'(?ms)^===== (\d+(?: \([A-Bivx]+\))?) \(.*?(?=^===== |\Z)',t))
out=[]
for n in ('Prediction paper English A','Prediction paper English B','Mock English 1','Mock English 2','Mock English 3'):
    B=blocks(n); out+= [f'######## {n}']+[B[k] for k in B if int(k.split()[0])<=6]
open('work/check/SECRET english 1-6.txt','w').write('\n'.join(out)); print('questions 1 to 6:',sum(x.startswith('=====') for x in out),len('\n'.join(out))//1000,'kB')
ch=[]
for p in 'AB':
    B=blocks(f'Prediction paper English {p}'); places=C.plan(f'Prediction paper English {p}')[1]; old={u for v in O['papers'][p].values() for u in v}
    for k,u in places:
        if u not in old: ch.append(f'PAPER {p} '+B[k])
open('work/check/SECRET english swapped.txt','w').write('\n'.join(ch)); print('swapped places',len(ch),len('\n'.join(ch))//1000,'kB')
ix=collections.defaultdict(set); [ix[r['n']].add(r['uid']) for r in csv.DictReader(open(D+'SECRET-parts-English.csv'))]; pl={}
for m in P['mocks']:
    for k,u in C.plan(f'Mock English {m}')[1]: pl[u]=(f'Mock English {m}',k)
for p in 'AB':
    for k,u in C.plan(f'Prediction paper English {p}')[1]: pl[u]=(f'Prediction paper English {p}',k)
S={}; n=0; o=[]
for l in open(D+'SECRET-relations-English.txt'):
    if l.startswith('X '):
        z=[t.strip() for t in l[2:].split('|')]; m=re.match(r'(\d+)([a-h]?)',z[0])
        for u in sorted(ix[m[1]]):
            if u in pl:
                nme,k=pl[u]; S.setdefault(nme,blocks(nme)); R=V.rows(u); r=R['abcdefgh'.index(m[2])] if m[2] else R[0]; n+=1; o.append(f"### doubt {n} | {r['instance_id']} | {nme} question {k} part {r['part'] or '-'} | reader: {z[1]}: {' | '.join(z[2:])}\n{S[nme][k]}")
open('work/check/SECRET english doubts.txt','w').write('\n'.join(o)); print('doubts in papers and mocks',n,len('\n'.join(o))//1000,'kB')
