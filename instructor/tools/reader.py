#!/usr/bin/env python3
"""reader.py - everything a fresh reader needs for one subject (DESK 2 and the first look of DESK 3): the three prediction papers and mock number 1
as pictures (two pages side by side), our typeset questions beside the board's own print (sidebyside.py), and the order for the reader.

    python3 instructor/tools/reader.py CHE|MAT|PHY <new folder OUTSIDE the repository> [mock number, 1 by default]

The order is written to <folder>/ORDER.txt: give it to ONE helper who built none of this. The pictures hold what Kashvi is to sit unseen:
they are never committed and never looked at in the session she reads; the helper reports places only."""
import glob, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
NAME = {'CHE': ('Chemistry', 33, 70), 'MAT': ('Maths', 38, 80), 'PHY': ('Physics', 33, 70)}
LOOK = {'CHE': 'formulas and equations (index, charge, arrow, condition over the arrow, state), structures drawn (every bond, ring, group and its place), names, units',
        'MAT': 'fractions, powers, roots, limits of integrals, matrices and determinants (every entry), signs of inequality, vector arrows and hats, sets and intervals (round or square bracket), figures and shaded regions',
        'PHY': 'powers of ten, units, sub- and superscripts, vector arrows and hats, minus signs, circuit and ray figures with all their labels'}


def pictures(pdf, name, out, dpi=112):
    import pymupdf
    from PIL import Image
    d = pymupdf.open(pdf); n = 0
    for i in range(0, d.page_count, 2):
        ims = [Image.frombytes('RGB', (x.width, x.height), x.samples) for x in (d[p].get_pixmap(dpi=dpi) for p in range(i, min(i + 2, d.page_count)))]
        s = Image.new('RGB', (sum(m.width for m in ims) + 8 * (len(ims) - 1), max(m.height for m in ims)), (120, 120, 120)); a = 0
        for m in ims:
            s.paste(m, (a, 0)); a += m.width + 8
        n += 1; s.convert('L').quantize(32).save(f'{out}/{name}-{n:02d}.png', optimize=True)
    return f'{name}-01..{n:02d}.png'


def order(s, D, P, pairs, k):
    n, q, tot = NAME[s]
    return f"""You are a CBSE Class 12 {n} examiner and a proof-reader. You built none of what you look at; you only check. One job, no other. Don't boot anything, don't read the repository's instruction files, don't change, create or commit any file in {ROOT}, start no helpers. Your notes go to {D}notes.md: write them after EVERY part and every paper, so that a stopped run can go on (if the file is already there with notes, go on from it).

WHAT THIS IS: three practice papers (A, B, C; {q} questions, {tot} marks each) and one mock (M1, a whole board paper), all made of real board questions, each with its KEY (the board's own marking scheme lines). A student will sit them.

SECRET: the student can read this conversation. NEVER write in your report, in a message, in a command, in printed output or in a file name what a question says, which topic or chapter it is from, or an answer. Name a fault only by paper, question number, side, part, KEY or paper, and the kind of fault ("A Q12 (ii): an index differs from the board's print", "B KEY Q30 line 3: sign broken", "C KEY Q7: the letter doesn't fit"). Your working belongs in your head or in notes.md, never in the report.

THE PICTURES (Read tool; each shows two pages side by side; read 4 or 5 of them in ONE step, all calls together, to save steps) in {D}:
- {P['side']}: every question we typeset ourselves ({pairs}), and under each, beside a grey bar, the same question as the board printed it.
- {', '.join(P[k] for k in P if k != 'side')}.
Where a picture isn't sharp enough, zoom: the PDFs are {D}SECRET-sidebyside-{s}.pdf, {ROOT}/papers/predictions-2027/ ("Kashvi · {n} 2027 · Prediction paper A.pdf", "… A · KEY.pdf", same for B and C) and {ROOT}/papers/mocks/ ("Mock {n} {k}.pdf", "Mock {n} {k} KEY.pdf"); cut the place out with pymupdf at 200 dpi into {D} and Read it.

PART 1, side by side. For every pair: is our version the same as the board's print in every word, number, sign, unit, option text and order of the options, and marks? Look hard at {LOOK[s]}. The board's OWN slips must stay as printed. Allowed: another line break, spaces around units, the label "(a)/(b)" printed our way, a comma or full stop. Not allowed: a changed or missing word, a lost symbol, another value, a "given" line left out, a part missing.

PART 2, work every question of A, B and C yourself from the printed page, both sides of every choice, then hold it against the KEY: right answer letter, every step belongs to this question, the marks beside the lines add up to the question's marks (one side at a time), a drawing in the KEY shows what its question asks. If you differ, work it again; if it is the board's own slip, say "board's slip" (the KEY should say so too: say whether it does). Is anything needed for the answer missing on the page (figure, table, given value, the line that says how many parts to do)? Is the same thing asked twice inside one paper, or does one question give away another's answer?

PART 3, every page of A, B, C and M1, paper and KEY. Faults: something cut off, overlapping, too small to read, an empty box, a broken sign, a heading or "OR" alone at the foot of a page, a question torn from its options, a figure missing or belonging to another question, a page left mostly empty for no reason, words of a clerk where the board's words should stand (how a scheme's page looks, file names, codes). Front page: Kashvi, subject, the paper's name, time 3 hours, maximum marks {tot}, lines for date and marks, instructions that fit the paper; no CBSE logo, nowhere the word "official". For M1 (the questions are the board's own print, pasted): look at every page, check that each KEY entry answers its question and its marks add up; you needn't work M1's questions in full, but work every one-mark question.

Look twice before you call something a fault, and zoom in first: a wrong alarm costs as much as a missed fault. Remarks like "so printed; …" or "Another way the board accepts" are wanted.

YOUR FINAL REPORT, at most 45 lines: first counts (pairs compared, questions worked, pages seen), then the faults, worst first, one line each, marked "must be mended" or "small", then what you couldn't check. Last four lines exactly: "A: PASS" or "A: n faults", the same for B, C and M1 (small faults don't stop a PASS; say "PASS, n small"). No summary of any content."""


if __name__ == '__main__':
    s, D = sys.argv[1], os.path.abspath(sys.argv[2]) + '/'; k = int(sys.argv[3]) if len(sys.argv) > 3 else 1; n = NAME[s][0]
    if D.startswith(ROOT):
        raise SystemExit('the folder must lie outside the repository')
    os.makedirs(D, exist_ok=True)
    r = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'sidebyside.py'), D, *(f'{s}:{a}' for a in 'ABC')], capture_output=True, text=True); m = re.search(r'(\d+) typeset questions', r.stdout)
    if not m:
        raise SystemExit(r.stdout[-600:] + r.stderr[-600:])
    Q = {'side': f'{D}SECRET-sidebyside-{s}.pdf'}; pp = os.path.join(ROOT, 'papers', 'predictions-2027', f'Kashvi · {n} 2027 · Prediction paper ')
    for a in 'ABC':
        Q[a + '-paper'], Q[a + '-KEY'] = pp + a + '.pdf', pp + a + ' · KEY.pdf'
    mk = os.path.join(ROOT, 'papers', 'mocks', f'Mock {n} {k}'); Q['M1-paper'], Q['M1-KEY'] = mk + '.pdf', mk + ' KEY.pdf'
    for f in glob.glob(D + '*.png'):
        os.remove(f)
    P = {x: pictures(f, x, D) for x, f in Q.items()}; open(D + 'ORDER.txt', 'w', encoding='utf-8').write(order(s, D, P, int(m[1]), k))
    print(s, m[1], 'typeset questions beside the print |', sum(len(glob.glob(f'{D}{x}-*.png')) for x in Q), 'pictures | order in', D + 'ORDER.txt')
