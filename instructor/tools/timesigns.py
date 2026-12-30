"""timesigns.py - the kinds of fault a reader found in Maths (30 Dec 2026), looked for by code in every question and KEY line of the papers, mocks and the bank:
a times sign set as the letter x, d(theta) torn, a formula left as words, a Greek xi out of "x i^", code words in the dark print. Places and masked text only.
usage: python3 -I instructor/tools/timesigns.py [n lines a kind]. What it lists is to be looked at by eye: a variable x stands there as well."""
import sys,os,re,html,csv,collections; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0]=[R+'/instructor/tools',R+'/tools']
import mathtext as m
import papers,mocks,qrender
sub='MAT'; v=papers.Vault(sub); M=mocks.Mocks(sub); hide=lambda x: re.sub(r'\d','#',re.sub(r"[A-Za-z']{2,}",lambda k:k[0] if k[0] in ('sin','cos','tan','sec','cot','cosec','log','dx','dy','dt','sqrt','vec','times','dfrac','theta','left','right','text','at','int','pi','operatorname','adj','hat') else k[0][0]+'~',x))
W=[(a,papers.plan(sub,a)['places']) for a in 'ABC']+[(f'M{n}',M.plans[n]) for n in M.papers]
B=[u for r in csv.DictReader(open(f'{papers.PRED}/bank-maths.csv',encoding='utf-8')) for u in r['uids'].split()]
rows=[(f'{w}-{p["no"]}',v.by[u]) for w,P in W for p in P for us in p['sides'].values() for u in us]+[('B',v.by[u]) for u in B]
T=collections.defaultdict(list); X=re.compile(r'(?<=[\d)\]}|]) x (?=\d|[(\[]|(?:sqrt|vec|sin|cos|tan|sec|cosec|cot|log|adj|pi|theta|lambda|det)\b|d ?\w+/d|[A-Zabcdhklnprtuvwyz]\b)')
def look(place,what,t):
    h=html.unescape(m.html(t,sub)); tex=re.findall(r'<tex[^>]*>(.*?)</tex>',h,re.S); a=len(X.findall(t))+len(re.findall('×',t)); b=h.count(r'\times')+re.sub(r'<tex[^>]*>.*?</tex>','',h,flags=re.S).count('×')
    if a>b: T['times signs in the source, fewer on the page'].append((place,what,a,b,' / '.join(hide(t[max(0,k.start()-22):k.end()+16]) for k in X.finditer(t))[:200]))
    for x in tex:
        if re.search(r'\\text\{[^{}]*=[^{}]*\}',x): T['a formula inside words'].append((place,what,hide(x)[:120]))
        if re.search(r'\\dfrac\{d[^{}]*\}\{d\}|d\\dfrac\{\\(?:theta|phi|alpha|beta)',x): T['d theta torn'].append((place,what,hide(x)[:120]))
        if re.search(r'\\xi\b',x): T['a Greek xi'].append((place,what,hide(x)[:120]))
        if re.search(r'[)\]}]\s*/\s*(?:\\left)?[(\[]|\\right\)\s*/',x): T['a fraction with brackets left flat'].append((place,what,hide(x)[:120]))
    dark=re.sub(r'<tex[^>]*>.*?</tex>','',h,flags=re.S)
    if re.search(r'(?<!\w)(?:sqrt|vec|theta|lambda|mu|alpha|beta|inf|int_|sum_|det|adj)\b\s*[(\[_^]|\w_\(|\w\^[\d(]',dark): T['code words in the dark print'].append((place,what,hide(re.sub(r'<[^>]+>','',dark))[:120]))
n=0
for place,r in rows:
    for w,t in (('question',r['stem'] or ''),('options',r['options'] or '')): n+=1; look(place,w,qrender.printed(r,t))
    for s in v.scheme(r)[0]: n+=1; look(place,'KEY',qrender.clean(qrender.printed(r,s['step_text'],True),False)[0])
print(n,'texts of',len(rows),'rows')
for k,x in T.items():
    print('==',k,len(x),dict(collections.Counter('bank' if p[0]=='B' and len(p[0])==1 else p[0].split('-')[0] for p in x)))
    for y in x[:int(sys.argv[1]) if len(sys.argv)>1 else 16]: print('  ',*y)
