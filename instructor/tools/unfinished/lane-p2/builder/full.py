#!/usr/bin/env python3
"""full text and scheme of the unreserved questions of a chapter with the given codes (reserved and held ones only counted)"""
import sys, collections
sys.path.insert(0,'instructor/tools')
import pack
from milib import label, fmt, kind
sub, ch, codes = sys.argv[1], sys.argv[2], set(sys.argv[3].split(','))
n = int(sys.argv[4]) if len(sys.argv) > 4 else 900
C = pack.Chapter(sub, ch); v = C.v
hid = collections.Counter()
for f in C.fams:
    r = v.by[f]; c = v.code_of(r)
    if c not in codes: continue
    if C.reserved(f): hid[c]+=1; continue
    s = C.show(f)
    st,_ = v.scheme(s)
    if not st: st,_ = v.scheme(r)
    print(f"\n[{c}] {label(s)} [{fmt(v.marks(s) or v.marks(r))}] {r['topic_id']} uid {f}\n  Q: {' '.join((s['stem'] or r['stem']).split())[:n]}" + (f"\n  O: {s['options'][:300]}" if s['options'] else ''))
    print('  S: ' + ' / '.join(' '.join(x['step_text'].split()) + (f" [{x.get('marks') or x.get('step_marks') or ''}]") for x in st)[:n])
print('\nhidden (reserved or held), only counted:', dict(hid))
