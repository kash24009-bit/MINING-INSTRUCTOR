"""every short and long answer question of English literature, once, and the extract parts of papers, mocks and bank, under their chapter, numbered, for one reading"""
import sys,re,json,collections,csv; sys.path[:0]=['instructor/tools','tools']
import check_pe_eng as C, eng_core as E
V=C.vault('ENG'); P=json.load(open('instructor/predictions/2027/eng-plan.json')); used={u for p in P['papers'].values() for v in p.values() for u in v}|set(P['bank'])|{u.uid for u in E.US if u.pid in P['mocks'].values()}
strip=lambda t: re.sub(r'\s+',' ',C.bare(t)).strip()
def out_(t):
    o,d=[],0
    for c in t:
        if c in '([': d+=1
        if d==0: o.append(c)
        if c in ')]' and d: d-=1
    return re.sub(r'\s+',' ',''.join(o)).strip()
import scheme_text as ST
G=collections.defaultdict(list); ix=[]; n=0; NAME={r['chapter']:r['chapter_name'] for r in V.syl.values()}
for q in (10,11,12,13):
    for g in E.groups([u for u in E.US if u.q==q]):
        n+=1; u=next((x for x in g if x.uid in used),g[0]); r=u.rows[0]; a=' ; '.join(re.sub(r'^(Step\s*-?\d+\s*[:,]\s*)?Content\s*[-–:]*\s*\d?\s*(marks?)?\s*[:–-]*\s*','',ST.strip(x['step_text'])) for x in V.steps(r) if x['step_kind'] not in('accuracy','organisation','format')); st=re.sub(r'(Attempt|Answer) any (one )?(of the )?(two|following)[^.:]*[.:]','',strip(r['stem']))
        for i,c in enumerate(u.ch): G[c].append((q,f"[{n}] Q{q} | {st[:420]} -> {a[:200]}" if not i else f"[{n}] Q{q} (also under chapter {u.ch[0]}) | {st[:140]} …"))
        ix+=[(n,x.uid) for x in g]
for q in (7,8,9):
    for u in E.US:
        if u.q==q and u.uid in used:
            n+=1; ix.append((n,u.uid)); L=[]
            for i,r in enumerate(u.rows): L.append(f"{'abcdefgh'[i]}) {re.sub(r'(?i)(complete the (?:following )?(?:sentence|statement)?|select the correct option|choose the correct option)[^.:]*[.:]','',strip(r['stem']))[:170]}"+(f" || {strip(r['options'])[:110]}" if r['options'] else '')+f" -> {ST.strip(V.steps(r)[0]['step_text'])[:80] if V.steps(r) else ''}")
            G[u.ch[0]].append((q,f"[{n}] extract | {re.sub(r'^Extract from [^:]*: *','',ST.context(u.context))[:200]}\n    "+'\n    '.join(L)))
out=[]
for c in sorted(G): out.append(f'\n######## CHAPTER {c} {NAME[c]} ({len(G[c])})'); out+=[t for q,t in sorted(G[c],key=lambda x:(x[0] in (7,8,9),x[0]))]
open('work/check/SECRET groups English.txt','w').write('\n'.join(out)); csv.writer(open('work/check/SECRET groups English.csv','w')).writerows([('n','uid')]+ix); print(n,'questions,',len('\n'.join(out))//1000,'kB')
