"""Data lines of case parts: cleaned text of the notes file against the vault's own givens, passage record and figure record."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check')
from chk import *; import quotes as Q
by={label(r):r for r in v.I}
def nums(t): return collections.Counter(x.replace(',','') for x in re.findall(r'\d[\d,]*(?:\.\d+)?(?:/\d+)?',t or ''))
tot=collections.Counter()
for ch in CHS:
    for q in Q.parse(BANK[ch])+Q.parse(PACK[ch]):
        r=by[q['lab']]; u=r['instance_id']
        if u in SEC or u not in LEAD: 
            continue
        g=re.search(r'\*\[note: given above this part in the paper: (.*)\]\*',q['t'])
        if not g: tot['no data line']+=1; continue
        t=g.group(1); used='cleaned' if LEAD[u] and Q.ws(t)==Q.ws(LEAD[u]) else 'raw givens'
        tot[used]+=1
        if used=='raw givens': continue
        sib=[x for x in v.I if x['paper_id']==r['paper_id'] and x['q_no']==r['q_no']]
        raw=' '.join([r['givens'],r['stem']]); ctx=(v.cases.get(r['case_id']) or {}).get('context',''); figs=' '.join(f['description']+' '+f['values']+' '+f['labels_required'] for x in sib for f in v.figs.get(x['instance_id'],[])); allsib=' '.join(x['givens']+' '+x['stem'] for x in sib)
        new=[n for n in nums(t) if n not in nums(raw)]; new2=[n for n in new if n not in nums(ctx+' '+figs+' '+allsib)]
        lost=[n for n in nums(r['givens']) if n not in nums(t)]
        if new2 or lost: say(ch,q['n'],q['lab'],'\n    cleaned:',t[:600],'\n    raw    :',r['givens'][:700],'\n    numbers not in the vault:',new2,'| numbers left out:',lost)
print(dict(tot))
