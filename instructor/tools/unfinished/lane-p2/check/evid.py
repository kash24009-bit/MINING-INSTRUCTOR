"""Priorities evidence and the '2027 watch' lines against the saved topic forecast."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check')
from chk import *; import packnums as N, points as P
T={r['rank']:r for r in rd('instructor/predictions/2027/maths-topics.csv')}
low={'HIGH':'MEDIUM','MEDIUM':'LOW','LOW':'LOW'}
for ch in CHS:
    F=N.famdata(ch); live=[x for x in F.values() if not x['dele']]; ok=0; bad=0; per=collections.defaultdict(list); lev={}
    for n,l in enumerate(lines(PACK[ch]),1):
        m=re.match(r'^\| (\d+) \| (.+?) \(§([\d.]+)\) \| ([\d.]+) \| (\d+)× in (\d+) papers? \| (.+?) \| (.+?) \| \*\*(\w+)\*\* \| (.+) \|$',l)
        if not m: continue
        idea=m.group(2).replace('\\|','|'); L=m.group(9); ev=m.group(10)
        e=re.match(r'^topic (\d+) of (\d+)(?: is (\w+))?[: ]+\(?([\d.]+|under 0\.1) marks expected, on (\d+%) of papers\)?[;,] this idea (?:only )?([\d.]+|under 0\.1), (?:in (\d) of (\d) years|not yet in a board year)$',ev)
        if not e: bad+=1; say('  not read',ch,n,ev); continue
        t=T[e.group(1)]; s=N.stats([x for x in live if x['idea']==idea])
        exp=f"{float(t['marks_expected']):.1f}" if float(t['marks_expected'])>=.05 else 'under 0.1'
        good=[t['chapter']==ch, e.group(2)==str(len(T)), e.group(4)==exp, e.group(5)==t['chance_on_one_paper'], (e.group(3) or t['level'])==t['level'], int(e.group(7) or 0)==len(s['years']), L in (t['level'],low[t['level']]) or e.group(6)=='under 0.1', L==t['level'] or bool(e.group(3)) or t['level']=='LOW']
        # the rules printed above the table
        if len(s['years'])<=1 or s['n']<=1: good.append(L!='HIGH')
        if e.group(6)=='under 0.1': good.append(L=='LOW')
        lev[idea]=(L,e.group(1),e.group(6),len(s['years']))
        per[e.group(1)].append((idea,L,0.05 if e.group(6)=='under 0.1' else float(e.group(6))))
        if all(good): ok+=1
        else: bad+=1; say('  row',ch,n,good,ev,'| topic file',t['level'],t['marks_expected'],t['chance_on_one_paper'],s['years'])
    print(ch,'evidence rows right',ok,'not right',bad)
    for t,xs in sorted(per.items()): print('   topic',t,T[t]['level'],T[t]['marks_expected'],'sum of its ideas',round(sum(x for _,_,x in xs),2),[(L,x) for _,L,x in xs])
    w=0
    for I in P.ideas(ch):
        for n,l in I['L']:
            m=re.match(r'^8\. \*\*2027 watch:\*\* (\w+) \(topic (\d+)(?: is (\w+))?, this idea ([\d.]+|under 0\.1) marks, (?:in (\d) of 4 years|not yet in a board year)\)\.$',l)
            if not l.startswith('8. **2027'): continue
            if not m: say('  watch not read',n,l[:200]); continue
            a=lev[I['name']]
            if (m.group(1),m.group(2),m.group(4),int(m.group(5) or 0))!=a: say('  watch differs',ch,n,l,a)
            else: w+=1
    print('   2027 watch lines equal to the table',w)
