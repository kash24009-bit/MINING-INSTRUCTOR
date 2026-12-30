#!/usr/bin/env python3
"""clerkwords.py - words of the miner's clerk ("labelled", "printed", "the paper's part", a stray bracket or comma) that stand in the board's own dark
print of a KEY instead of in a grey note. A reader found five by eye on 30 December 2026 (L-68); this finds them in every KEY by code.

    python3 -I instructor/tools/clerkwords.py PHY|CHE|MAT [papers | mocks | both]        (both is the default; about half a minute per subject)

Every word that could tell what a question asks is masked (first letter and ~), numbers are #, formulas are ⟨x⟩: the list may be read in the chat."""
import csv, html, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import bank, mocks, papers
SHOW = set('''printed print prints over the arrow just below image drawn drawing each adjacent ring rings labelled double between opposite above beside this mark marks with no words word it is in on at of a an and by from
 top bottom picture figure structure structures bond bonds single box written under text beneath next line lines second first page label scheme's scheme paper's paper part parts table column columns row heading head
 which that following answer question option options statement statements assertion reason list sic stands stand handwritten pasted blurred cell cells half halves award awarded split shared together scan font type set sets
 alternative alternatives number numbers given twice again without show shows clear unclear legible after before'''.split())
CLERK = re.compile(r"\b(?:labelled|printed|prints|scheme(?:'s)?|drawn|drawing|figure:|table:|row \d|heading|typed|sic|blank|pasted|handwritten|legible|unclear|column|paper's|stands|just below|just above)\b"
                   r"|\[\s|\(\s|\s\)|\s\]|,,|\(\)|\[\]|;;| ;|\s,|/ ?$|^[/,;:.)\]]", re.I)
OURS = re.compile(r'Note from the scheme|Also worth the board|the board prints this mark with no words')          # our own lead words


def mask(x):
    return re.sub(r'\d', '#', re.sub(r"[A-Za-z']+", lambda m: m[0] if m[0].lower() in SHOW else (m[0][0] + '~' if len(m[0]) > 1 else 'x'), x))


def main(sub, what='both'):
    v = papers.Vault(sub); pics = bank.pictures(sub); T = {r['topic_id']: r for r in csv.DictReader(open(f'{papers.PRED}/{papers.SUB[sub][0]}-topics.csv', encoding='utf-8'))}
    P = [(a + str(p['no']), p, T) for a in 'ABC' for p in papers.plan(sub, a)['places']] if what != 'mocks' else []
    if what != 'papers':
        M = mocks.Mocks(sub); P += [(f'M{n}-{p["no"]}', p, M.T) for n in M.papers for p in M.plans[n]]
    seen = hits = 0
    for name, p, topics in P:
        k = papers.keybody(sub, 'x', [p], v, topics, pics)[0].split('<div class="yours')[0]
        for i, b in enumerate(re.split(r'(?=<div class="(?:step|alt|sd|or))', k)[1:], 1):
            seen += 1; x = re.sub(r'<tex[^>]*>.*?</tex>', '⟨x⟩', re.sub(r'<span class="note[^"]*">.*?</span>', ' ', b, flags=re.S), flags=re.S)
            x = re.sub(r'\s*\*?\s*[½¼¾\d]+\s*$', '', re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()); h = [m[0].strip() or m[0] for m in CLERK.finditer(x)]
            if h and not OURS.search(x):
                hits += 1; print(name, 'block', i, h[:4], '|', mask(x)[:190])
    print(f'{sub}: {seen} pieces of KEY looked at, {hits} to look at by eye')


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in papers.SUB:
        sys.exit(__doc__)
    main(*sys.argv[1:3])
