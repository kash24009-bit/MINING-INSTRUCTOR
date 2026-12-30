"""My own application of MAT-CHNN-rules.csv: family uid -> idea."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check2')
from chk import *
def load(ch):
    return rd(f'instructor/packs/MAT-CH{ch}-rules.csv')
def idea_of(ch, rules=None):
    R=rules or load(ch); out={}; how={}
    U=[];C=[];K=collections.defaultdict(list)
    for r in R:
        kw=r['keywords']
        if kw.startswith('uid:'): U.append((re.compile(kw[4:]),r['idea']))
        elif kw.startswith('code:'):
            rest=kw[5:]; p=rest.split(' ',1); C.append((re.compile(p[0]),re.compile(p[1],re.I) if len(p)>1 else None,r['idea']))
        else: K[r['topic_id']].append((re.compile(kw,re.I),r['idea']))
    for f in {v.family(r) for r in v.I if r['chapter']==ch}:
        r=v.by[f]; t=r['stem']+' '+r['options']; code=v.code_of(r)
        got=None
        for rx,i in U:
            if rx.fullmatch(f): got=(i,'uid'); break
        if not got:
            for rx,k,i in C:
                if code and rx.fullmatch(code) and (k is None or k.search(t+(' '+r['givens'] if '(?#givens)' in k.pattern else ''))): got=(i,'code'); break
        if not got:
            for rx,i in K.get(r['topic_id'],[]):
                if rx.search(t): got=(i,'kw'); break
        out[f]=got[0] if got else None; how[f]=got[1] if got else None
    return out,how
if __name__=='__main__':
    for ch in CHS:
        R=load(ch); print(ch,list(R[0].keys()),len(R)); 
        for r in R:
            k=r['keywords']
            # uid rules can name kept questions: show only that a uid rule exists
            if k.startswith('uid:'): print('  uid rule,', len(k),'characters ->',r['idea'][:70])
            else: say('  ',r['topic_id'],'|',k[:200],'->',r['idea'][:70])
