"""index.py - the instructor's index of one subject (INSTRUCTOR.md §4 step 3, MI-02 §4).
Usage: python3 instructor/tools/index.py PHY   -> instructor/index/physics.csv"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import Vault, kind, series, label, NAMES, ROOT, TYPE_WORDS, write_csv, fmt  # noqa: E402

COLS = ['uid', 'source_label', 'year', 'exam', 'paper_kind', 'set', 'series', 'region', 'question_number', 'section', 'type', 'marks',
        'chapter', 'chapter_name', 'ncert_section', 'topic_id', 'topic', 'idea', 'pattern_code', 'ncert_anchor', 'twist', 'has_figure',
        'has_scheme', 'scheme_from', 'internal_choice_pair', 'case_id', 'family', 'copy_of', 'concept_twin_key', 'concept_twins',
        'deleted_syllabus', 'vi_alt', 'text_location']
TWIST = {'AR': 'assertion-reason', 'GRF': 'graph data', 'PRF': 'show-that', 'DRV': 'derivation'}


def twist(v, r):
    st = r['stem'].lower()
    if r['case_id']:
        return 'case'
    if r['q_type'] in TWIST:
        return TWIST[r['q_type']]
    if 'incorrect' in st or 'not correct' in st or 'false' in st:
        return 'incorrect statement'
    if r['has_figure'] == 'y' and ('graph' in st or 'plot' in st):
        return 'graph data'
    if 'show that' in st or 'prove that' in st:
        return 'show-that'
    return 'plain'


def sections(sub):
    from milib import read_csv
    return {r['topic_id']: f"{r['section_no']} {r['section_name']}" for r in
            read_csv(os.path.join(ROOT, 'instructor', 'packs', 'ncert_sections.csv')) if r['subject'] == sub}


def build(sub):
    v = Vault(sub)
    sec = sections(sub)
    src = open(os.path.join(ROOT, 'work', 'vaults', sub, 'SOURCE.txt'), encoding='utf-8').read().split('\n')[2].split(': ')[1]
    tw = collections.Counter()
    keys = {}
    for r in v.I:
        if kind(r) == 'VI' or v.family(r) != r['instance_id']:
            continue
        k = v.code_of(r) or f"{r['topic_id']}|{r['q_type']}"
        keys[r['instance_id']] = k
        tw[k] += 1
    rows = []
    for r in v.I:
        t = v.syl.get(r['topic_id'], {})
        st, frm = v.scheme(r)
        code = v.code_of(r)
        fam = v.family(r)
        k = code or f"{r['topic_id']}|{r['q_type']}"
        rows.append({
            'uid': r['instance_id'], 'source_label': label(r), 'year': r['year'], 'exam': r['exam'], 'paper_kind': kind(r),
            'set': r['paper_code'].split('/')[-1] if r['paper_code'].count('/') >= 2 else '', 'series': series(r['paper_code']),
            'region': '', 'question_number': f"{r['q_no']}{r['side']}" + (f"({r['part']})" if r['part'] else ''),
            'section': r['section'], 'type': TYPE_WORDS.get(r['q_type'], r['q_type']), 'marks': fmt(v.marks(r)),
            'chapter': r['chapter'], 'chapter_name': t.get('chapter_name', ''), 'ncert_section': sec.get(r['topic_id'], ''), 'topic_id': r['topic_id'],
            'topic': t.get('topic', ''), 'idea': v.reg[code]['name'] if code else '', 'pattern_code': code, 'ncert_anchor': '',
            'twist': twist(v, r), 'has_figure': r['has_figure'], 'has_scheme': 'y' if st else 'n', 'scheme_from': frm,
            'internal_choice_pair': r['choice_pair_id'], 'case_id': r['case_id'], 'family': fam,
            'copy_of': r['rel_to'] if r['rel'] in ('shuffle', 'variant') else '', 'concept_twin_key': k,
            'concept_twins': max(tw[k] - (1 if keys.get(fam) == k else 0), 0),
            'deleted_syllabus': 'y' if v.deleted(r) else 'n', 'vi_alt': 'y' if kind(r) == 'VI' else 'n',
            'text_location': f"{src} · l1/INSTANCES.csv · page {r['source_page']}"})
    out = os.path.join(ROOT, 'instructor', 'index', NAMES[sub].lower() + '.csv')
    write_csv(out, COLS, rows)
    blank = {c: sum(1 for x in rows if not str(x[c])) for c in COLS}
    print(f"{sub}: {len(rows)} rows -> {os.path.relpath(out, ROOT)}; blank fields: " +
          ', '.join(f"{c} {n}" for c, n in blank.items() if n))


if __name__ == '__main__':
    build(sys.argv[1])
