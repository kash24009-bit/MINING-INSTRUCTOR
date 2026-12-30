"""every question part of a subject under its topic, short, numbered, for one reading: which parts ask the same thing"""
import sys,re,json,collections,csv; sys.path[:0]=['instructor/tools','tools']
import check_pe_eng as C
sub=sys.argv[1]; V=C.vault(sub); out=[]; ix=[]
if sub=='PHE':
    Q=collections.OrderedDict()
    for r in V.I:
        if r['vi_alt']!='y' and r['year']!='2022' and r['chapter']!='X11': Q.setdefault((r['paper_id'],int(r['q_no'])),[]).append(r)
    G=collections.defaultdict(list); strip=lambda t: re.sub(r'\s+',' ',C.bare(t)).strip()
    for n,((p,q),rs) in enumerate(Q.items(),1):
        many=len(rs)>1
        for i,r in enumerate(rs):
            pid=f'{n}'+('abcdefgh'[i] if many else ''); st=re.sub(r'Given below are (?:the )?two statements.*?(?=Assertion)|In the context of the (?:above|given).*$|Read (?:both )?the .*? carefully[^.:]*[.:]','',strip(r['stem']))
            if many and r['part'].startswith('d') and i: st='(same question as '+f'{n}a) '+(re.findall(r'\(([^()]*)\)',r['stem'])[-1] if False else re.sub(r'\([^()]*\)',' ',r['stem']).strip())
            a=strip(re.sub(r'\((?:marks? )?printed[^()]*\)','',' ; '.join(x['step_text'] for x in V.steps(r)))); al=strip(' ; '.join(x['alt_accepted'] for x in V.steps(r) if x['alt_accepted'])); t=r['topic_id'] or 'U-'+r['chapter']
            G[(r['chapter'],t)].append(f"[{pid}] {r['section']} | {st[:330]}"+(f" || {strip(r['options'])[:190]}" if r['options'] else '')+f" -> {a[:230]}"+(f' (+ {al[:110]})' if al and len(a)<160 else '')); ix.append((pid,n,f'{p}-Q{q:02d}',r['instance_id']))
    ch=None
    for (c,t),L in sorted(G.items()):
        if c!=ch: out.append(f'\n######## UNIT {c}'); ch=c
        out.append(f"== {V.syl[t]['topic'][:120] if t in V.syl else 'other questions of this unit'} ({len(L)})"); out+=L
w='PE' if sub=='PHE' else 'English'; open(f'work/check/SECRET groups {w}.txt','w').write('\n'.join(out)); csv.writer(open(f'work/check/SECRET groups {w}.csv','w')).writerows([('part','n','uid','instance')]+ix); print(len(ix),'parts of',len({x[1] for x in ix}),'questions,',len('\n'.join(out))//1000,'kB')
