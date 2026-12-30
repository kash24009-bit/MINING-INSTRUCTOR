"""The open questions of one idea (kept ones filtered out before anything is printed)."""
import sys
from chk import *; import rules
def show(ch,pats,stem=420,opt=200,giv=260,sch=0):
    m,how=rules.idea_of(ch)
    for pat in pats:
        F=[f for f,i in m.items() if i and re.search(pat,i)]
        op=[f for f in F if f not in SECF and not v.deleted(v.by[f])]
        name=sorted({m[f] for f in F})
        print(f'#### {ch} {name}: {len(F)} questions, {len(F)-len(op)} kept or deleted (not shown)')
        for f in sorted(op,key=lambda f:(v.code_of(v.by[f]),f)):
            c=[r for r in v.copies[f]]; r=next((x for x in c if kind(x) in('MAIN','COMPT')),v.by[f]); r0=v.by[f]
            g=' '.join((LEAD.get(r['instance_id']) or r0['givens'] or '').split())
            s=' '.join(r['stem'].split()); o=' '.join(r['options'].split())
            line=f"- {label(r)} [{v.marks(r):g}] {v.code_of(r0)[-3:]} {r0['q_type']} {how[f]}: {s[:stem]}{'…' if len(s)>stem else ''}"+(f" — {o[:opt]}" if o else '')+(f" || GIVENS: {g[:giv]}" if g and giv else '')
            if sch:
                st=v.scheme(r)[0]; line+=' || SCHEME: '+' / '.join(' '.join(x['step_text'].split()) for x in st)[:sch]
            say(line)
if __name__=='__main__':
    show('03',['^AB need not'],sch=160)
    show('04',['^Determinant of a multiple','^Determinant of a product'],sch=160)
    show('06',['^Set up the function'],stem=300,giv=230)
