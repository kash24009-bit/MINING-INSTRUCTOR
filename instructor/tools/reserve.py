"""Mock reserve (INSTRUCTOR.md §2 rule 8, §4 step 6; MI-00 D11).
Whole board papers (a series: its three sets), newest first, until TARGET full mocks are held.
Visually-impaired papers (55/B and the like) and vi_alt rows are never reserved or served.
Usage: python3 instructor/tools/reserve.py PHY   (rewrites that subject's rows in instructor/ledgers/reserve.csv)"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools'))
from mi import load_table
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'instructor', 'ledgers', 'reserve.csv')
USED = os.path.join(ROOT, 'instructor', 'ledgers', 'pack_used.csv')
TARGET = 10
COLS = ['subject', 'uid', 'year', 'exam', 'paper_code', 'series', 'chapter', 'q_no', 'side', 'part', 'rel', 'mock_no', 'reserved_on']

def series(pc):
    return '/'.join(pc.split('/')[:-1])

def build(sub, today='2026-12-07'):
    I = load_table(sub, 'l1/INSTANCES.csv')
    used = set()
    if os.path.exists(USED):
        used = {r['uid'] for r in csv.DictReader(open(USED, encoding='utf-8'))}
    cand = {}
    for r in I:
        if r['exam'] != 'MAIN' or r.get('vi_alt') == 'y' or '/B' in r['paper_code'] or r['paper_code'].count('/') < 2:
            continue
        cand.setdefault((r['year'], series(r['paper_code'])), []).append(r)
    order = sorted(cand, key=lambda k: (-int(k[0]), [int(x) if x.isdigit() else 99 for x in k[1].split('/')]))
    chosen, rows = [], []
    for k in order:
        if len(chosen) >= TARGET:
            break
        if any(r['instance_id'] in used for r in cand[k]):
            continue  # a Pack already quoted this paper: it is no longer unseen (MI-00 D11)
        chosen.append(k)
        for r in cand[k]:
            rows.append({'subject': sub, 'uid': r['instance_id'], 'year': r['year'], 'exam': r['exam'], 'paper_code': r['paper_code'],
                         'series': k[1], 'chapter': r['chapter'], 'q_no': r['q_no'], 'side': r['side'], 'part': r['part'],
                         'rel': r['rel'], 'mock_no': len(chosen), 'reserved_on': today})
    keep = []
    if os.path.exists(OUT):
        keep = [r for r in csv.DictReader(open(OUT, encoding='utf-8')) if r['subject'] != sub]
    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(keep + rows)
    print(f"{sub}: {len(chosen)} full mocks reserved ({', '.join(y + ' ' + s for y, s in chosen)}); {len(rows)} rows; "
          f"{len(order) - len(chosen)} other main series left free")
    return chosen

if __name__ == '__main__':
    build(sys.argv[1])
