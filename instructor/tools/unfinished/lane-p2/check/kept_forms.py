"""How the files treat forms that only kept questions have: counts only."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check')
from chk import *; import packnums as N, points as P
from milib import TYPE_WORDS
W={'MCQ':'MCQ','AR':'assertion-reason','NUM':'numerical','APP':'application','PRF':'proof','CON':'explain or give reason'}
tail=collections.Counter()
for ch in CHS:
    F=N.famdata(ch); live={f:x for f,x in F.items() if not x['dele']}
    only=0; kinds=collections.Counter(); shown=0
    for I in P.ideas(ch):
        FS=[x for x in live.values() if x['idea']==I['name']]
        base=[x for x in FS if x['reg'] or x['sqp']]
        for q in {x['o']['q_type'] for x in base}:
            G=[x for x in base if x['o']['q_type']==q]
            if all(x['sec'] for x in G):
                only+=1
                for n,l in I['L']:
                    m=re.match(r'\s+- '+re.escape(W[q])+r' \((\d+)\)(.*)$',l)
                    if m:
                        t=re.sub(r'\d+','#',m.group(2)); tail[t[:120]]+=1; shown+=1
    print(ch,'forms of an idea that only kept questions have:',only,'- their twist lines found:',shown)
for t,c in tail.items(): say(c,'x tail:',repr(t))
