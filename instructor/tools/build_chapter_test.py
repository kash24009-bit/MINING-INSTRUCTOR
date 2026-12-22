#!/usr/bin/env python3
"""Builds one Chapter Test (INSTRUCTOR.md §5.5, MI-03 §5) from a spec file in instructor/tests/.

The spec names each question by its board paper and number; every question prints as the board's own
print, cropped without the board's number by crop_question.py (nothing retyped), under the test's own
number, with its marks and a confidence box (1-3) beside it (INSTRUCTOR.md §5.2). No source labels on
the paper. The KEY ("Open only after pens down.") carries, per question: the answer, the board-format
answer, the scheme's value points word for word with their marks (paper.key_md, from the vault), where
marks are lost, and where her known slips would cost marks. Every total, count and minute is computed.

    python3 instructor/tools/build_chapter_test.py instructor/tests/<spec>.py
Writes papers/<date>/<date> Chapter Test <Subject> Ch <n>.md/.pdf, its KEY and plan, runs the gate.
"""
import collections, importlib.util, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import Vault, label, fmt, ROOT, NAMES, write_csv  # noqa: E402
import paper, mi_gate  # noqa: E402
from render import render  # noqa: E402

BOX = r'\fbox{\rule{0pt}{1.6ex}\hspace{1.4em}}'
CM_PER_PX = 2.54 / 200 * 0.88      # crops are 200 dpi; printed a little smaller than the board's own size


def load(path):
    spec = importlib.util.spec_from_file_location('spec', path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def width(name, sub):
    from PIL import Image
    w = Image.open(os.path.join(ROOT, 'figures', sub, name + '.png')).width
    return f'{min(17.0, w * CM_PER_PX):.1f}cm'


def height_cm(name, sub):
    from PIL import Image
    im = Image.open(os.path.join(ROOT, 'figures', sub, name + '.png'))
    return im.height * min(17.0, im.width * CM_PER_PX) / im.width


def keep(cm):
    """start a new page unless <cm> of space is left (the needspace test, written out): a question's number and
    its print never part at a page foot"""
    return (f'\\par\\penalty-100\\begingroup\\dimen0={cm:.1f}cm\\dimen2=\\pagegoal\\advance\\dimen2 by -\\pagetotal'
            f'\\ifdim\\dimen0>\\dimen2\\ifdim\\dimen2>0pt\\vfil\\fi\\break\\fi\\endgroup\n')


def build(spec_path):
    S = load(spec_path)
    v = Vault(S.SUB)
    sub, subj = S.SUB, NAMES[S.SUB]
    rate = S.MIN_PER_MARK
    # a custom test (MI-03 §7) sets NAME, TITLE and KIND in its spec; a Chapter Test uses the defaults
    name = getattr(S, 'NAME', f'{S.DATE} Chapter Test {subj} Ch {S.CHAPTER}')
    title = getattr(S, 'TITLE', f'Chapter Test · {subj} · Ch {S.CHAPTER} {S.CHAPTER_NAME}')
    outdir = os.path.join('papers', S.DATE)
    os.makedirs(os.path.join(ROOT, outdir), exist_ok=True)
    plan, body, keyb = [], [], []
    marks_of, sec_marks, sec_qs = {}, collections.OrderedDict(), collections.OrderedDict()
    for q in S.QUESTIONS:
        rows = sorted([r for r in v.I if r['paper_id'] == q['paper'] and r['q_no'] == str(q['q'])],
                      key=lambda r: (r['side'] or '', r['part'] or '', r['instance_id']))
        if not rows:
            raise SystemExit(f"{q['paper']} Q{q['q']} not in the vault")
        m = sum(v.marks(r) for r in rows if r['side'] != 'B')
        marks_of[q['n']] = m
        sec_marks[q['sec']] = sec_marks.get(q['sec'], 0) + m
        sec_qs.setdefault(q['sec'], []).append(q['n'])
        q['rows'], q['marks'] = rows, m
        crop = f"QN-{q['paper']}-Q{int(q['q']):02d}"
        for r in rows:
            plan.append({'slot': q['n'], 'uid': r['instance_id'], 'label': label(r), 'marks': fmt(v.marks(r)),
                         'section': q['sec'], 'print': 'whole', 'printed': crop, 'why chosen': q['why'],
                         'checks passed': 'board item; taught chapter; not served; not reserved; not VI; syllabus IN; scheme lines'})
        q['crop'] = crop
    total = sum(marks_of.values())
    if abs(total - S.TOTAL) > 1e-9:
        raise SystemExit(f'marks {fmt(total)} do not add to {S.TOTAL}')
    need = total * rate
    # ---- the paper
    head = [f'---\ntitle: "{title}"\n---\n',
            f'**{S.DAY_LINE}**\n', f'**Maximum marks: {fmt(total)} · Time allowed: {S.MINUTES} minutes**\n',
            '*' + paper.FRONT.format(subj=subj) + '*\n', '**General Instructions:**\n']
    n_q = len(S.QUESTIONS)
    gi = [f'This question paper contains {n_q} questions. All questions are compulsory.']
    letters = list(sec_qs)
    gi.append(f'This question paper is divided into {len(letters)} sections: ' + ', '.join(f'Section {x}' for x in letters) + '.')
    for x in letters:
        qs = sec_qs[x]
        each = {fmt(marks_of[n]) for n in qs}
        rng = f'Question {qs[0]}' if len(qs) == 1 else f'Questions {qs[0]} to {qs[-1]}'
        gi.append(f'Section {x}: {rng} {"carries" if len(qs) == 1 else "carry"} '
                  f'{"/".join(sorted(each))} mark{"s" if each != {"1"} else ""} {"each" if len(qs) > 1 else ""}'
                  f'{S.SECTION_KIND.get(x, "")}.'.replace(' .', '.').replace('  ', ' '))
    gi += S.EXTRA_INSTRUCTIONS
    gi.append('Write a confidence mark (1, 2 or 3) in the box beside each question: 3 = sure, 1 = a guess. '
              'Your teacher marks your most confident errors first.')
    head.append('\n'.join(f'{i}. {t}' for i, t in enumerate(gi, 1)) + '\n')
    cur = None
    for q in S.QUESTIONS:
        need_cm = min(height_cm(q['crop'], sub) + 1.2, 24)
        if q['sec'] != cur:
            cur = q['sec']
            m = sec_marks[cur]
            body.append(keep(need_cm + 1.5))   # a section heading never stands alone at a page foot
            body.append(f'\n## Section {cur} · {fmt(m)} marks · about {round(m * rate)} minutes\n')
        for blk in S.BLOCKS_BEFORE.get(q['n'], []):
            body.append(blk['text'] + '\n')
            if blk.get('crop'):
                body.append(f"![]({paper.fig_path(sub, blk['crop'])}){{width={width(blk['crop'], sub)}}}\n")
        mk = fmt(q['marks'])
        body.append(keep(need_cm))
        body.append(f"**{q['n']}.** \\hfill{{}} *{mk} mark{'s' if q['marks'] != 1 else ''}* · confidence {BOX}\n\n"
                    f"![]({paper.fig_path(sub, q['crop'])}){{width={width(q['crop'], sub)}}}\n")
    md = os.path.join(ROOT, outdir, name + '.md')
    open(md, 'w').write('\n'.join(head) + '\n---\n' + '\n'.join(body) + '\n')
    # ---- the KEY
    k = [f'---\ntitle: "KEY · {title} · {S.DATE}"\n---\n',
         '**Open only after pens down.**\n', f'**{paper.KEY_TOP}**\n', f'*{paper.MARK_RULE}*\n']
    k += [x + '\n' for x in S.KEY_FRONT]
    k.append(f'**Marks:** {fmt(total)} · **questions:** {n_q} · **sections:** ' +
             ', '.join(f'{x} {fmt(sec_marks[x])}' for x in letters) +
             f' · **time:** {S.MINUTES} minutes for about {need:.0f} at {fmt(rate)} minutes a mark.\n')
    k.append('\n---\n')
    for q in S.QUESTIONS:
        srcs = sorted({label(r).rsplit(' · Q', 1)[0] + f" · Q{q['q']}" for r in q['rows']})
        k.append(f"## Q{q['n']} · {fmt(q['marks'])} mark{'s' if q['marks'] != 1 else ''} · {'; '.join(srcs)}\n")
        K = q['key']
        k.append(f"**Answer.** {K['answer']}\n")
        k.append(f"**Board-format answer** (written by the instructor from the scheme's value points):\n\n{K['model']}\n")
        k.append('**Value points, word for word from the official marking scheme, with their marks:**\n')
        k.append(paper.key_md(v, q['n'], q['rows']))
        k.append(f"**Where marks are lost.** {K['loss']}\n")
        if K.get('slips'):
            k.append(f"**{getattr(S, 'SLIPS_LABEL', 'Her known slips, here.')}** {K['slips']}\n")
        k.append('\n---\n')
    k += [x + '\n' for x in S.KEY_END]
    key = os.path.join(ROOT, outdir, name + ' KEY.md')
    open(key, 'w').write('\n'.join(k))
    write_csv(os.path.join(ROOT, outdir, name + '.plan.csv'), paper.PLAN_COLS, plan)
    pdf, miss = render(md)
    kpdf, kmiss = render(key)
    if miss or kmiss:
        raise SystemExit(f'missing glyphs: {miss + kmiss}')
    fails = mi_gate.gate(os.path.join(outdir, name), sub, getattr(S, 'KIND', 'chapter'), S.TOTAL, S.MINUTES, rate=rate, v=v)
    print(f'BUILT {name}: {n_q} questions, {len(plan)} KEY rows, {fmt(total)} marks, sections ' +
          ', '.join(f'{x}={fmt(sec_marks[x])}' for x in letters) + f'; gate {"PASS" if not fails else "FAIL " + str(fails)}')
    return fails


if __name__ == '__main__':
    sys.exit(1 if build(sys.argv[1]) else 0)
