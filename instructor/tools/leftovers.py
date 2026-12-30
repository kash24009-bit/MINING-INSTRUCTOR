#!/usr/bin/env python3
"""leftovers.py - words of the miner that still stand in the KEYs that are printed ("pasted picture", "printed below (d)", "cut off").

    python3 -I instructor/tools/leftovers.py CHE papers|mocks|bank

Papers and mocks are shown masked (first letters only), the bank in words. Most hits are wanted remarks ("so printed; ..."); what only
tells how the page looks goes at its cause, in the rules of qrender.clean (SPOT, CLERK), and every KEY line is compared before and after."""
import sys,re,collections,html,csv,os; 
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path[:0] = [R + '/instructor/tools', R + '/tools']
import qrender,bank,papers,mocks; from milib import Vault
sub=sys.argv[1]; v=Vault(sub); s=papers.SUB[sub][0]; pics=bank.pictures(sub); T={r['topic_id']:r for r in csv.DictReader(open(f'{papers.PRED}/{s}-topics.csv',encoding='utf-8'))}
W=r"\b(pasted|text layer|dpi|raster|watermark|low-res\w*|illegible|unreadable|blurred|superimposed|overprint\w*|typeset|glyph\w*|marks cell|marks column|answer cell|the cell(?= \()|step labels?|no label|printed (?:as|in|on|at|below|above|beside|with|without|once|under|after|before|again)|as printed|sic|drawn (?:as|in|with|only)|the drawn|picture|scan(?:ned)?|miner|vault|the paper's|this row|the row|carried|carries|block arrow|hollow|leftmost|caption)\b"
def txt(k): t=re.sub(r'<style.*?</style>','',k,flags=re.S); t=re.sub(r'<svg.*?</svg>|<img[^>]*>',' ▣ ',t,flags=re.S); t=re.sub(r'<tex[^>]*>.*?</tex>',' ⟨⟩ ',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); return re.sub(r'\s+',' ',html.unescape(t))
KEEP=set('pasted text layer dpi raster watermark illegible unreadable blurred superimposed typeset glyph glyphs marks cell column answer the step label labels printed as in on at below above beside with without once under after before again sic drawn only picture scan scanned miner vault paper this row carried carries block arrow hollow leftmost caption so and of a an is not no drawing equation reaction figure scheme'.split())
hide=lambda x: re.sub(r'\d','#',re.sub(r'[A-Za-z]{2,}',lambda m:m[0] if m[0].lower() in KEEP else m[0][0]+'~',x))
C=collections.Counter()
def look(place,t,open_):
    for m in re.finditer(W,t):
        C[place[0]+' '+m[0]]+=1; x=t[max(0,m.start()-80):m.start()]+'⟦'+m[0]+'⟧'+t[m.end():m.end()+70]; print(place,'|',x if open_ else hide(x))
what=sys.argv[2]
if what=='papers':
    for a in 'ABC':
        for p in papers.plan(sub,a)['places']:
            k,_=papers.keybody(sub,'x',[p],v,T,pics); look(f'P{a}{p["no"]}',txt(k.split('<div class="newpage">')[0].split('</p>',1)[1]),False)
if what=='mocks':
    M=mocks.Mocks(sub)
    for n in M.papers:
        for p in M.plans[n]:
            k,_=papers.keybody(sub,'x',[p],v,M.T,pics); look(f'M{n}K{p["no"]}',txt(k.split('<div class="newpage">')[0].split('</p>',1)[1]),False)
if what=='bank':
    for r in csv.DictReader(open(f'{papers.PRED}/bank-{s}.csv',encoding='utf-8')):
        sr=[v.by[u] for u in r['scheme_uids'].split()]; look(f"B{r['rank'] if 'rank' in r else r['topic_id']}.{r['item_no']}",txt(qrender.key(v,sr,pics)),True)
print(sub,what,dict(C))
