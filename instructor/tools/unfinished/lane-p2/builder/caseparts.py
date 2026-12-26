"""the case parts a Pack quotes in full (model questions), with what the vault holds above them"""
import re, sys
sys.path.insert(0,'instructor/tools')
import pack
from milib import label
lab={}
for ch in sys.argv[1:]:
    C=pack.Chapter('MAT',ch); v=C.v
    bylab={}
    for f in C.fams:
        if not C.reserved(f):
            s=C.show(f); bylab.setdefault(label(s),[]).append(s)
    import glob
    P=open(glob.glob(f'packs/Maths Ch {ch} Chapter Pack.md')[0],encoding='utf-8').read()
    for m in re.finditer(r'^### (\d+)\. (.*?)\n.*?^7\. \*\*Model question:\*\* (.*?) \[', P, re.S|re.M):
        for s in bylab.get(m[3],[]):
            if s['case_id'] or len(s['stem'])<60:
                print(f"\nCh {ch} idea {m[1]} {m[2][:50]} | {m[3]} | uid {s['instance_id']} | {s['stem'][:200]}\n   givens: {s['givens'][:300]}\n   context: {v.cases.get(s['case_id'],{}).get('context','-')[:700]}")
