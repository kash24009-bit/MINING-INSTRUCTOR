"""lead lines for every open case part of my chapters: the vault's own givens (never for a reserved or held question)"""
import csv, re, sys
sys.path.insert(0,'instructor/tools')
import pack
p='instructor/packs/MAT-pack-notes.csv'
rows=list(csv.reader(open(p,encoding='utf-8')))
have={r[1] for r in rows if r[0]=='lead'}; new=0
for ch in sys.argv[1:]:
    C=pack.Chapter('MAT',ch); v=C.v
    for f in C.fams:
        if C.reserved(f) or v.deleted(v.by[f]): continue
        s=C.show(f)
        if s['case_id'] and s['givens'].strip() and s['instance_id'] not in have:
            rows.append(['lead',s['instance_id'],'']); have.add(s['instance_id']); new+=1
def clean(t):
    """the vault's own figure numbers mean nothing to a reader"""
    t=re.sub(r'[,;]\s*(?:picture|photograph|illustration) F-[\w-]+\s*$', '', t)
    t=re.sub(r'\((\w+) F-[\w-]+', r'(\1', t)
    return re.sub(r'\b(\w+) F-[\w-]+', r'the \1', t)
head,body=rows[0],rows[1:]
import milib
V=milib.Vault('MAT')
for r in body:
    if r[0]=='lead':
        g=V.by[r[1]]['givens']; r[2]=clean(g) if clean(g)!=g else ''
print(sum(1 for r in body if r[0]=='lead' and r[2]),'lead lines cleaned of figure numbers; left over:',sum(1 for r in body if 'F-' in (r[2] or V.by[r[1]]['givens']) and r[0]=='lead'))
with open(p,'w',encoding='utf-8',newline='') as f:
    csv.writer(f,lineterminator='\n').writerows([head]+sorted(body))
print(new,'new lead lines,',len(body),'in all')
