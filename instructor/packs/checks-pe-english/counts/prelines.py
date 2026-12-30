import sys,json; sys.path[:0]=['instructor/tools','tools']
import eng_core as E, mend_pe_eng as M
P=M.plan('ENG'); ex=sorted({u.uid for u in E.US if u.q in (7,8,9) and u.exam!='SQP' and u.crop and min(E.TW[u.uid])==u.uid}|{u.uid for u in E.US if u.uid in {x for p in P['papers'].values() for v in p.values() for x in v}|set(P['bank']) and u.q in (7,8,9)}|{u.uid for u in E.US if u.pid in P['mocks'].values() and u.q in (7,8,9)})
R=M.lines_shared(ex); print(len(ex),'extracts; pairs that share a fifth of their lines and more',sum(len(v) for v in R.values())//2,'; half and more',sum(x>=.5 for v in R.values() for x in v.values())//2)
