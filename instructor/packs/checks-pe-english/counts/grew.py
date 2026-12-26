import glob,os,json,collections,re
from PIL import Image, ImageChops
P=json.load(open('instructor/predictions/2027/eng-plan.json')); pa={u for p in P['papers'].values() for v in p.values() for u in v}; c=[]
for f in sorted(glob.glob('work/check/old/*.png')):
    g='work/crops/ENG/'+os.path.basename(f); u=os.path.basename(f)[:-4]
    if os.path.getmtime(g)<=os.path.getmtime(f): continue
    a,b=Image.open(f).convert('L'),Image.open(g).convert('L')
    if a.size!=b.size or ImageChops.difference(a,b).getbbox(): c.append(('paper' if u in pa else 'mock' if u.rsplit('-Q',1)[0] in P['mocks'].values() else 'bank' if u in P['bank'] else 'free',u,b.size[1]-a.size[1],b.size[0]-a.size[0]))
print(collections.Counter(x[0] for x in c)); print('bank and free',[(x[1][5:],x[2],x[3]) for x in c if x[0] in('bank','free')][:40]); print('papers and mocks, by question number: change in height and width',[(x[0],re.search(r'-Q(\d\d)',x[1])[1],x[2],x[3]) for x in c if x[0] in('paper','mock')]); json.dump(c,open('work/check/grew.json','w'))
