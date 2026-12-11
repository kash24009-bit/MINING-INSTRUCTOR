"""blueprint.py - the 2026-27 blueprint of each subject, from the sample paper's BLUEPRINTS row (INSTRUCTOR.md §4 step 4).
Usage: python3 instructor/tools/blueprint.py PHY   -> instructor/blueprints/physics.md (+ parse() for the mock builder)"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import Vault, NAMES, ROOT, TYPE_WORDS, fmt  # noqa: E402

SQP = {'PHY': 'SQP2627-042', 'MAT': 'SQP2627-041', 'CHE': 'SQP2627-043'}


def parse(bp):
    """'A:1-16:1;B:17-21:2;...' -> [(section, first, last, marks)]; choice 'B:20,21;C:27' -> {section: [q,...]}"""
    secs = []
    for s in bp['sections'].split(';'):
        name, rng, m = s.split(':')
        a, b = rng.split('-')
        secs.append((name, int(a), int(b), int(m)))
    ch = {}
    for s in (bp['choice_rule'] or '').split(';'):
        if ':' in s:
            name, qs = s.split(':')
            ch[name] = [int(q) for q in qs.split(',') if q.strip().isdigit()]
    return secs, ch


def build(sub):
    v = Vault(sub)
    bp = v.bp.get(SQP[sub])
    out = os.path.join(ROOT, 'instructor', 'blueprints', NAMES[sub].lower() + '.md')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if not bp:
        open(out, 'w', encoding='utf-8').write(f"# {NAMES[sub]} blueprint 2026-27\n\nMissing: the 2026-27 sample paper is not in the vault yet. "
                                               "No mock or Weekly Test in this subject until it is (INSTRUCTOR.md §4 step 4).\n")
        print(sub, 'missing')
        return
    secs, ch = parse(bp)
    rows = [r for r in v.I if r['paper_id'] == SQP[sub]]
    L = [f"# {NAMES[sub]} ({SUBJ_CODE[sub]}) · blueprint 2026-27",
         f"*From the 2026-27 sample paper's BLUEPRINTS row (`{SQP[sub]}`) in the vault; computed by `instructor/tools/blueprint.py`. "
         f"Every mock and Weekly Test in {NAMES[sub]} follows it (INSTRUCTOR.md §5.6).*", '',
         f"- **Questions:** {bp['n_questions']} · **total marks:** {bp['total_marks']} · **time:** 3 hours (10:30 am to 1:30 pm), "
         f"15 minutes' reading time",
         f"- **Internal choices in the sample paper:** " + '; '.join(f"Section {k}: Q{', Q'.join(map(str, q))}" for k, q in ch.items()) +
         ". Board papers place their choices differently from year to year (the 2026 main papers: computed per paper by the mock builder); a mock keeps each board question's choice exactly as the board printed it.",
         '', '| Section | Questions | Marks each | Count | Section marks | Kinds of question part in the sample paper (side A of each choice) |', '|---|---|---|---|---|---|']
    total = 0
    for name, a, b, m in secs:
        n = b - a + 1
        total += n * m
        kinds = collections.Counter(TYPE_WORDS.get(r['q_type'], r['q_type']) for r in rows if r['section'] == name and r['side'] != 'B')
        L.append(f"| {name} | Q{a} to Q{b} | {m} | {n} | {n * m} | " + ', '.join(f"{k} {c}" for k, c in kinds.most_common()) + ' |')
    L.append(f"| **All** | | | **{bp['n_questions']}** | **{total}** | |")
    L += ['', f"- **Case-based:** the 4-mark section ({', '.join(n for n, a, b, m in secs if m == 4)}) holds the case-based questions, "
          f"{sum(b - a + 1 for n, a, b, m in secs if m == 4)} of them.",
          "- **Competency-based share:** CBSE states it in its assessment scheme, not on the sample paper; the vault holds no row for it. "
          "Mocks keep it by using whole board questions, whose competency mix is the board's own.",
          f"- **Check:** sections add to {total} marks; the BLUEPRINTS row says {bp['total_marks']}: " + ('match.' if str(total) == bp['total_marks'] else 'MISMATCH: ask the miner.')]
    open(out, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(sub, out, total)


SUBJ_CODE = {'PHY': '042', 'MAT': '041', 'CHE': '043'}

if __name__ == '__main__':
    for s in sys.argv[1:]:
        build(s)
