"""Setup 8 sample page: one of each thing a paper must print (INSTRUCTOR.md §4 step 8).
Run: python3 instructor/tools/sample/make_sample.py  -> instructor/tools/sample/sample.pdf, then checks it."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from milib import Vault
from render import latex_of, render, pdf_text, skeleton

HERE = pathlib.Path(__file__).resolve().parent
items = {s: {r['instance_id']: r for r in Vault(s).I} for s in ('PHY', 'MAT', 'CHE')}
mq = items['MAT']['SQP2627-041-Q01']
pq = items['PHY']['2025-5562-Q32A-i']
cq = items['CHE']['2026-5621-Q01']
cr = items['CHE']['SQP2627-043-Q24-I']


def opts(r, sub):
    return '\n\n'.join('\\(%s) %s' % (o.split(')', 1)[0].strip(), latex_of(o.split(')', 1)[1].strip(), sub))
                       for o in r['options'].split(' | ') if o.strip())


md = f"""---
title: "Sample page · the paper pipeline"
---

**1. A stacked fraction, an integral and a vector (typeset by hand).**

$$\\int_0^{{\\pi/2}} \\frac{{\\sin x}}{{\\sin x+\\cos x}}\\,dx=\\frac{{\\pi}}{{4}},\\qquad \\vec{{F}}=q\\left(\\vec{{v}}\\times\\vec{{B}}\\right),\\qquad \\frac{{1}}{{4\\pi\\varepsilon_0}}\\frac{{q_1q_2}}{{r^2}}$$

**2. A chemical equation with conditions over the arrow.**

$$\\ce{{CH3COOH ->[LiAlH4][H3O+] CH3CH2OH}}\\qquad \\ce{{2CH3CHO ->[dil. NaOH][\\Delta] CH3CH=CHCHO + H2O}}$$

**3. A board question with its cropped figure** (SQP 2026-27 · Q1, Maths).

{latex_of(mq['stem'].replace('[graph]', '').strip(), 'MAT')}

![](figures/MAT/F-SQP2627-041-01.png){{width=6cm}}

{opts(mq, 'MAT')}

**4. Vault text converted automatically** (Board 2025 · 55/6/2 · Q32 (a)(i), Physics).

{latex_of(pq['stem'], 'PHY')}

**5. Chemistry vault text converted automatically** (Board 2026 · 56/2/1 · Q1; SQP 2026-27 · Q24 (I)).

{latex_of(cq['stem'], 'CHE')}

{opts(cq, 'CHE')}

{latex_of(cr['stem'], 'CHE')}
"""
p = HERE / 'sample.md'
p.write_text(md)
pdf, missing = render(p)
txt = pdf_text(pdf)
ok = True
print('missing glyphs:', missing or 'none'); ok &= not missing
for bad in ('\\', '$', '^{', '_{', '�'):
    if bad in txt:
        print('raw maths or broken glyph in PDF text:', repr(bad)); ok = False
S = skeleton(txt)
for name, r, sub in (('MAT', mq, 'MAT'), ('PHY', pq, 'PHY'), ('CHE', cq, 'CHE'), ('CHE', cr, 'CHE')):
    k = skeleton(r['stem'], vault=True, sub=sub)
    print(r['instance_id'], 'text matches the vault' if k in S else 'TEXT DIFFERS'); ok &= k in S
print('SAMPLE', 'PASS' if ok else 'FAIL', pdf)
