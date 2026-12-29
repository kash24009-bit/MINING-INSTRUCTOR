#!/usr/bin/env python3
"""pack_check.py - draws what a second pair of eyes takes back to the vault (MI-00 D17, D18: whoever built a thing never checks it).

  python3 instructor/tools/pack_check.py "packs/Maths Ch 03 Chapter Pack.md" [--seed 2027]

It reads only the finished Pack and its Bank, never the vault, and draws at random (same seed, same draw) 15 quotes (8 questions, 7 scheme
lines) and 15 numbers. It says what the file claims; whether the claim is true is for the checker to find out in the vault with code of
their own, never with pack.py."""
import os, random, re, sys

path = sys.argv[1]
seed = sys.argv[sys.argv.index('--seed') + 1] if '--seed' in sys.argv else '2027'
rnd = random.Random(f'{os.path.basename(path)} {seed}')
pack = open(path, encoding='utf-8').read().splitlines()
bank = open(path.replace('Chapter Pack', 'Chapter Bank'), encoding='utf-8').read().splitlines()
QUOTE = re.compile(r'^(?:- \*\*|7\. \*\*Model question:\*\* )(.+? · Q\w+(?:\(\w+\))*(?: \(VI paper\))?) \[([\d.]+)\]: (.*?)(?:\*\* ?\(also in (\d+) other sets?\)|\*\*)?$')
STEP = re.compile(r'^    - (.*) \*\*\[([\d. +]*)\]\*\*$')
CUT = ' (scheme lines in the Bank)'
qs, st, idea = [], [], ''
for name, lines in (('Pack', pack), ('Bank', bank)):
    cur = None
    for n, l in enumerate(lines, 1):
        h = re.match(r'^##+ \d+\. (.+?)(?: \(§.*\))?$', l)
        if h:
            idea, cur = h.group(1), None
        m = QUOTE.match(l)
        if m:
            cur = m.group(1); qs.append((name, n, idea, m.group(1), m.group(2), m.group(3).replace(CUT, ''), m.group(4)))
            continue
        s = STEP.match(l)
        if s and cur:
            st.append((name, n, idea, cur, s.group(1), s.group(2)))
nums, idea = [], ''
for n, l in enumerate(pack, 1):
    h = re.match(r'^### \d+\. (.+)$', l)
    if h:
        idea = h.group(1)
    w = re.match(r'1\. \*\*Weight:\*\* asked (\d+) times? in (\d+) of (\d+) mined years \((.*?)\), in (\d+) of (\d+) papers, ([\d.]+) marks? in all(?:; VI papers only: (\d+))?(?:; sample papers: (\d+))?', l)
    if w:
        for what, v in (('questions asked in regular board papers', w.group(1)), ('years asked in', f'{w.group(2)}: {w.group(4)}'), ('regular board papers that printed it', w.group(5)),
                        ('marks in all, each question once', w.group(7)), ('questions printed in VI papers only', w.group(8)), ('questions of sample papers only', w.group(9))):
            if v:
                nums.append((n, f'idea "{idea}"', what, v))
    y = re.match(r'\| (20\d\d) \| (\d+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|$', l)
    if y:
        for what, v in (('main papers', y.group(2)), ('average compulsory marks a main paper', y.group(3)), ('average marks on OR side A', y.group(4)), ('average marks on OR side B', y.group(5))):
            nums.append((n, f'the whole chapter, {y.group(1)}', what, v))
    a = re.match(r'\*\*In all:\*\* asked (\d+) times? in .*?, in (\d+) of (\d+) papers, ([\d.]+) marks in all.*?(?:only: (\d+) more)?\.?$', l)
    if a:
        for what, v in (('questions asked in regular board papers', a.group(1)), ('regular board papers that hold the chapter', a.group(2)), ('marks in all', a.group(4)), ('questions of VI papers only', a.group(5))):
            if v:
                nums.append((n, 'the whole chapter', what, v))
    r = re.match(r'\*\*Reserved for mocks: don\'t use:\*\* (\d+) questions of this chapter \(printed (\d+) times', l)
    if r:
        nums += [(n, 'the whole chapter', 'questions reserved or held (families)', r.group(1)), (n, 'the whole chapter', 'their copies across the sets', r.group(2))]
    t = re.match(r'\| ([a-zA-Z/ -]+) \| (\d+) \| (.+) \|$', l)
    if t and 'Type' not in l:
        nums.append((n, 'the whole chapter', f'questions of the type "{t.group(1)}"', f'{t.group(2)} ({t.group(3)})'))
bq = [q for q in qs if q[0] == 'Bank']; pq = [q for q in qs if q[0] == 'Pack' and not q[5].endswith('...')]
draw = rnd.sample(pq, min(3, len(pq))); draw += rnd.sample(bq, 8 - len(draw))
print(f'{os.path.basename(path)} · seed {seed} · drawn from {len(qs)} question quotes, {len(st)} scheme lines, {len(nums)} numbers\n\nQUOTES')
for i, (f, n, idea, lab, m, t, also) in enumerate(draw, 1):
    print(f'Q{i} · {f} line {n} · idea "{idea}"\n    {lab} · marks {m}' + (f' · also in {also} other sets' if also else '') + f'\n    TEXT: {t}')
for i, (f, n, idea, lab, t, m) in enumerate(rnd.sample(st, min(15 - len(draw), len(st))), len(draw) + 1):
    print(f'Q{i} · {f} line {n} · a scheme line of {lab} · marks {m}\n    TEXT: {t}')
print('\nNUMBERS')
for i, (n, who, what, v) in enumerate(rnd.sample(nums, min(15, len(nums))), 1):
    print(f'N{i} · Pack line {n} · {who} · {what}: {v}')
