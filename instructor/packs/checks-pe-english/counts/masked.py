"""findings of a secret paper with every telling word blanked: only everyday words of checking are shown"""
import csv,re,sys
src=open('work/check/masked_words.txt').read().split() if False else None
exec(open('work/check/okw.py').read())
def mask(t): return re.sub(r'(▪\W*){3,}','▪▪ ',re.sub(r"[A-Za-z][A-Za-z'’-]*",lambda m: m[0] if m[0].lower().replace('’',"'") in OKW else '▪',t))
for r in csv.DictReader(open(sys.argv[1])):
    if r['severity']!="board's-own": print(r['paper'],'|',mask(r['place'])[:70],'|',r['kind'],r['severity'],'\n   ',mask(r['what'])[:430],'\n   =>',mask(r['suggestion'])[:300])
