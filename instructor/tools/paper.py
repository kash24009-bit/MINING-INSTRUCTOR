"""Builds a paper and its KEY from a list of vault rows (Setup 8, 11 Dec 2026).

One plan row per vault row. Rows of one printed question share a slot; OR sides keep the board's
order (side A, "OR", side B). How a row is printed (plan column `print`):
  text   the vault's own words, converted symbol by symbol (render.latex_of); `printed` holds the
         exact vault text used, always a piece of the stem with nothing added
  image  the board's own print, cropped from the source paper: figures/<SUB>/Q-<uid>.png
  whole  the whole printed question (number, all parts, OR sides, passage), cropped from the board's
         own print as one picture: figures/<SUB>/<name>.png, given as 'whole:<name>'; `printed`
         holds <name>. Used for mocks from scanned papers, so not one word is retyped.
A row's figures print under it from figures/<SUB>/<figure_id>.png; a case question's passage
prints from figures/<SUB>/CASE-<case_id>.png (the vaults hold the passage only in summary).
"""
import os, re, csv, pathlib, collections
from milib import Vault, label, fmt, ROOT, NAMES, write_csv
from render import latex_of, render

PLAN_COLS = ['slot', 'uid', 'label', 'marks', 'section', 'print', 'printed', 'why chosen', 'checks passed']
FRONT = ("Book shut · board format · write every step · photograph every page when time is up · "
         "the KEY stays closed; attach it with your photos in your next {subj} class.")
KEY_TOP = "For your teacher: attach with your photographed answers. Don't open it before."
MARK_RULE = ("Award only what the scheme awards, half marks exactly as the scheme gives them; "
             "a missing unit or label loses what the scheme says.")


def fig_path(sub, name):
    return os.path.join('figures', sub, name + '.png')


def img(sub, name, width):
    """the crop, or a plain note when it is not cropped yet (the gate's check 6 then fails)"""
    p = fig_path(sub, name)
    return f'![]({p}){{width={width}}}\n' if has_file(p) else f'*[figure {name} not cropped yet]*\n'


def has_file(rel):
    return os.path.exists(os.path.join(ROOT, rel))


def printed_text(r):
    """The vault text printed for a row: the whole stem (the vault stores each part with its label)."""
    return r['stem'].strip()


def options(r):
    out = []
    for o in [x for x in r['options'].split(' | ') if x.strip()]:
        m = re.match(r'\s*([A-D])\)\s*(.*)', o)
        out.append((m.group(1), m.group(2)) if m else ('', o))
    return out


def question_md(v, slot, rows, prints):
    sub = v.sub
    whole = {p for p in prints.values() if p.startswith('whole:')}
    if whole:
        return '\n'.join(img(sub, w.split(':', 1)[1], '17cm') for w in sorted(whole))
    lines, first = [], True
    case = rows[0].get('case_id')
    if case:
        lines.append(f'**{slot}.** Read the passage and answer the questions that follow.\n')
        lines.append(img(sub, 'CASE-' + case, '15cm'))
        first = False
    side = None
    for r in rows:
        if r['side'] == 'B' and side == 'A':
            lines.append('\n**OR**\n')
        side = r['side'] or side
        lead = f'**{slot}.** ' if first else ''
        first = False
        if prints.get(r['instance_id'], 'text') == 'image':
            lines.append(f'{lead}\n\n' + img(sub, 'Q-' + r['instance_id'], '16cm'))
            continue
        lines.append(lead + latex_of(printed_text(r), sub) + '\n')
        for f in v.figs.get(r['instance_id'], []):
            lines.append(img(sub, f['figure_id'], '7cm'))
        for k, o in options(r):
            lines.append((f'\\({k}) ' if k else '') + latex_of(o, sub) + '\n')
    return '\n'.join(lines)


def key_md(v, slot, rows):
    out = []
    for r in rows:
        out.append(f'**{slot}** · {label(r)} · {fmt(v.marks(r))} mark(s)\n')
        st, src = v.scheme(r)
        if not st:
            out.append('No scheme lines in the records for this item: key by the instructor, INFERRED.\n')
            continue
        if src == 'origin':
            out.append('*Scheme lines TRANSFERRED from the same question in another set of this series (word for word).*\n')
        # The vault writes an alternative method (and a note on the whole question) on every step
        # it covers. Such a text prints once, as its own block under the steps, with its mark split;
        # a text that belongs to one step only stays beside that step.
        count = collections.Counter(s['alt_accepted'] for s in st if s['alt_accepted'])
        block = [a for a in count if count[a] > 1 or re.match(r'\s*Alternatively\b', a)]
        for s in st:
            a = s['alt_accepted']
            alt = f" (also accepted: {latex_of(a, v.sub)})" if a and a not in block else ''
            out.append(f"- {latex_of(s['step_text'], v.sub)} · **{s['marks']}**{alt}\n")
        for a in block:
            m = re.match(r'\s*Alternatively\s*(?:\((?:printed\s*)?([^)]*)\))?\s*:?\s*(.*)', a, re.S)
            if m:
                split = (f" · mark split as printed: **{m.group(1).strip()}**" if m.group(1)
                         else ' · the scheme prints no split for this method')
                out.append(f"*Alternative method*{split}\n\n> {latex_of(m.group(2).strip(), v.sub)}\n")
            else:
                out.append(f"*Note from the scheme:* {latex_of(a, v.sub)}\n")
    return '\n'.join(out)


def build(name, sub, slots, outdir, kind, minutes, total, why='', extra_front='', staff=(), sections=None):
    """slots: list of (slot, [rows], {uid: 'text'|'image'}); sections: {slot: (section letter, heading)}.
    Writes <name>.md/.pdf, <name> KEY.md/.pdf and <name>.plan.csv into outdir. Returns the paths."""
    v = Vault(sub) if isinstance(sub, str) else sub
    sub = v.sub
    od = pathlib.Path(ROOT, outdir)
    od.mkdir(parents=True, exist_ok=True)
    subj = NAMES[sub]
    head = [f'---\ntitle: "{name}"\n---\n']
    for s in staff:
        head.append(f'*{s}*\n')
    head.append(f'**{fmt(total)} marks · {minutes} minutes**\n')
    head.append('*' + FRONT.format(subj=subj) + '*\n')
    if extra_front:
        head.append(extra_front + '\n')
    body, keyb, plan = [], [], []
    cur = None
    for slot, rows, prints in slots:
        if sections and slot in sections and sections[slot][0] != cur:
            cur = sections[slot][0]
            body.append(f'\n## {sections[slot][1]}\n')
        body.append(question_md(v, slot, rows, prints))
        keyb.append(key_md(v, slot, rows))
        for r in rows:
            p = prints.get(r['instance_id'], 'text')
            shown = printed_text(r) if p == 'text' else ''
            if p.startswith('whole:'):
                p, shown = 'whole', p.split(':', 1)[1]
            plan.append({'slot': slot, 'uid': r['instance_id'], 'label': label(r), 'marks': fmt(v.marks(r)),
                         'section': sections[slot][0] if sections and slot in sections else r['section'],
                         'print': p, 'printed': shown, 'why chosen': why,
                         'checks passed': ''})
    md = od / f'{name}.md'
    md.write_text('\n'.join(head) + '\n---\n' + '\n\n'.join(body) + '\n')
    key = od / f'{name} KEY.md'
    key.write_text(f'---\ntitle: "KEY · {name}"\n---\n\n**{KEY_TOP}**\n\n*{MARK_RULE}*\n\n' +
                   '\n'.join(f'*{s}*\n' for s in staff) + '\n---\n\n' + '\n\n'.join(keyb) + '\n')
    pl = od / f'{name}.plan.csv'
    write_csv(str(pl), PLAN_COLS, plan)
    pdf, miss = render(md)
    kpdf, kmiss = render(key)
    return {'md': md, 'pdf': pdf, 'key': key, 'keypdf': kpdf, 'plan': pl, 'missing': miss + kmiss}
