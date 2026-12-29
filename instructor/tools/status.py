"""status.py - writes the computed inventory part of instructor/STATUS.md (INSTRUCTOR.md §4 step 2).
Usage: python3 instructor/tools/status.py   (rewrites the block between the INVENTORY markers; keeps everything else)"""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import Vault, kind, series, NAMES, ROOT, fmt  # noqa: E402

STATUS = os.path.join(ROOT, 'instructor', 'STATUS.md')
A, B = '<!-- INVENTORY START (computed by instructor/tools/status.py) -->', '<!-- INVENTORY END -->'


def src(sub):
    t = open(os.path.join(ROOT, 'work', 'vaults', sub, 'SOURCE.txt'), encoding='utf-8').read()
    g = dict(re.findall(r'^(\w+): (.*)$', t, re.M))
    return g


def inventory():
    out = []
    for sub in ('PHY', 'MAT', 'CHE'):
        v = Vault(sub)
        s = src(sub)
        out.append(f"### {NAMES[sub]}")
        out.append(f"Vault read: `{os.path.basename(s['file'])}` on branch `{s['branch']}` of `{s['repository']}` (loaded {s['loaded']}). "
                   f"{len(v.I)} question rows, {sum(len(x) for x in v.steps.values())} scheme lines.")
        papers = collections.defaultdict(lambda: {'rows': 0, 'scheme': 0})
        for r in v.I:
            k = (r['year'], kind(r), r['exam'], r['paper_code'])
            papers[k]['rows'] += 1
            papers[k]['scheme'] += bool(v.steps.get(r['instance_id']))
        years = sorted({k[0] for k in papers})
        for y in years:
            bits = []
            for kd, word in (('MAIN', 'main'), ('COMPT', 'compartment'), ('VI', 'visually-impaired'), ('SQP', 'sample paper')):
                ps = sorted(k for k in papers if k[0] == y and k[1] == kd)
                if not ps:
                    continue
                if kd == 'SQP':
                    sch = 'with its marking scheme' if papers[ps[0]]['scheme'] else 'no marking scheme mined'
                    bits.append(f"the sample paper for {int(y) - 1}-{y[2:]} ({sch})")
                    continue
                ser = collections.defaultdict(list)
                for k in ps:
                    ser[series(k[3])].append(k)
                nsch = sum(1 for k in ps if papers[k]['scheme'])
                bits.append(f"{word}: {len(ser)} series, {len(ps)} papers ({', '.join(sorted(k[3] for k in ps))}); scheme lines on {nsch} of {len(ps)}")
            out.append(f"- **{y}:** " + '; '.join(bits))
        nb = v.board_years()
        sp = os.path.join(ROOT, 'work', 'vaults', sub, 'STATE.json')
        yc = sorted(y for y in set(json.load(open(sp)).get('years_closed', [])) if y in nb) if os.path.exists(sp) else []   # the miner's own state (L-43)
        out.append(f"- Board years held (main or compartment): {len(nb)} ({', '.join(nb)}). Years closed by the miner's year-end check: {', '.join(yc) or 'none'}.")
        unk = collections.Counter()
        for r in v.I:
            for c in ('topic_id', 'q_type', 'section', 'chapter'):
                if not r[c]:
                    unk[c] += 1
        pat = sum(1 for r in v.I if v.code_of(r))
        out.append(f"- Pattern codes (VERIFIED) on {pat} of {len(v.I)} rows. Rows missing a field: "
                   + (', '.join(f'{c} {n}' for c, n in sorted(unk.items())) or 'none'))
        nfig = sum(1 for r in v.I if r['has_figure'] == 'y')
        out.append(f"- Rows that need a figure: {nfig}. Figure crops held here: 0 (the paper PDFs are not in this repository; MI-02 §5).")
        out.append('')
    return '\n'.join(out)


def main():
    inv = A + '\n' + inventory() + B
    if os.path.exists(STATUS):
        t = open(STATUS, encoding='utf-8').read()
        t = re.sub(re.escape(A) + r'.*?' + re.escape(B), lambda m: inv, t, flags=re.S)
    else:
        t = inv
    open(STATUS, 'w', encoding='utf-8').write(t)
    print(inv)


if __name__ == '__main__':
    main()
