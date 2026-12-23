#!/usr/bin/env python3
"""Build an English Core (301) literature Chapter Pack and Chapter Bank from the English vault, by code.

Usage: python3 -I build_eng_pack.py <unpacked-vault-dir> <vault-chapter> [<vault-chapter> ...]
       (vault chapter 07 = Flamingo prose 1 The Last Lesson, 08 = Flamingo prose 2 Lost Spring; j/SYLLABUS.csv)

Every question, option, mark and scheme line is copied from the vault (ERRATA applied through the vault's own kit).
Only these are written by the builder, and each is labelled so: the short-answer idea groups (instructor/packs/ENG-rules.csv,
first match wins, the rest under "Other"), the 2027 watch rule, and the counts. A literature question on two texts counts in
both chapters (the vault's `also_chapter`). Questions are counted once (origins); sets 2 and 3 of a series add sets.
"""
import collections, csv, datetime, importlib.util, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'instructor', 'tools'))
from pack import mark_notes  # the miner's reading notes print as *[note: ...]* (LESSONS L-33)

V = sys.argv[1]
CHS = sys.argv[2:]
TODAY = datetime.date.today().isoformat()
sp = importlib.util.spec_from_file_location('engkit', os.path.join(V, 'tools', 'pyqkit.py'))
K = importlib.util.module_from_spec(sp); sp.loader.exec_module(K)
T = lambda rel: [dict(r) for r in K.table(V, rel, errata=(rel != 'l1/ERRATA.csv'))]
I = T('l1/INSTANCES.csv'); S = T('l1/STEP-AWARDS.csv'); CASES = {r['case_id']: r for r in T('l1/CASES.csv')}
SY = T('j/SYLLABUS.csv')
SRC = dict(l.split(': ', 1) for l in open(os.path.join(V, 'SOURCE.txt')).read().splitlines() if ': ' in l)
BY = {r['instance_id']: r for r in I}
STEPS = collections.defaultdict(list)
for s in S:
    STEPS[s['instance_id']].append(s)
for k in STEPS:
    STEPS[k].sort(key=lambda s: int(s['step_no'] or 0))
COPIES = collections.defaultdict(list)          # origin uid -> every row that prints it (itself and its shuffles)
for r in I:
    COPIES[r['instance_id'] if r['rel'] == 'origin' else r['rel_to']].append(r)
CHNAME = {r['chapter']: r['chapter_name'] for r in SY}
BOOK = {r['chapter']: r['unit'].split(': ')[-1] for r in SY}
BOOKNO = {}
for r in SY:
    if r['unit'].startswith('C Literature') and r['status'] == 'IN':
        b = BOOK[r['chapter']]
        if r['chapter'] not in BOOKNO:
            BOOKNO[r['chapter']] = sum(1 for c in BOOKNO if BOOK[c] == b) + 1
RULES = [r for r in csv.DictReader(open(os.path.join(ROOT, 'instructor', 'packs', 'ENG-rules.csv')))]
LEDGER = os.path.join(ROOT, 'instructor', 'ledgers', 'pack_used.csv')
FORM = {'9': 'extract', '10': 'short', '12': 'long'}
FORMNAME = {'extract': 'Extract questions (Q9: one prose extract of two, 6 marks)',
            'short': 'Short answers (Q10: any five of six, 40-50 words, 2 marks each)',
            'long': 'Long answers (Q12: one of two, 120-150 words, 5 marks)'}
QTYPE = {'MCQ': 'MCQ', 'OBJ': 'complete or true/false', 'INF': 'inference (short answer)', 'VOC': 'word meaning',
         'DVC': 'detail or device', 'SAQ': 'short answer', 'LAQ': 'long answer', 'AR': 'assertion-reason'}


def fm(x):
    x = float(x); return str(int(x)) if x == int(x) else '%g' % x


def in_ch(r, ch):
    return r['chapter'] == ch or re.search(r'also_chapter=[^;]*\b%s\b' % ch, r['extra'] or '')


def is_compt(r):
    return r['exam'] == 'COMPT'


def label(r):
    side = r['side'] or ''
    part = f"({r['part']})" if r['part'] else ''
    if r['exam'] == 'SQP':
        return f"SQP 2026-27 · Q{r['q_no']}{side}{part}"
    c = ' (compartment)' if is_compt(r) else ''
    return f"Board {r['year']}{c} · {r['paper_code']} · Q{r['q_no']}{side}{part}"


def marks(r):
    m = r['marks_part'] or ({'10': '2', '12': '5'}.get(r['q_no']) if r['q_no'] in ('10', '12') else '1')
    return float(m)


def years_of(rs):
    return sorted({r['year'] for r in rs if r['exam'] != 'SQP'})


def papers_of(rs):
    return sorted({c['paper_id'] for r in rs for c in COPIES[r['instance_id']] if c['exam'] != 'SQP'})


def short(t, n=170):
    t = ' '.join((t or '').split())
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' ...'


def qtext(r, n=None):
    t = r['stem'] + (' — ' + r['options'] if r['options'] else '')
    return short(t, n) if n else ' '.join(t.split())


def scheme(r, notes=True):
    """Scheme lines word for word. The Pack (notes=False) leaves out the miner's reading notes; the Bank keeps them."""
    out = []
    for s in STEPS.get(r['instance_id'], []):
        mk = f" **[{fm(s['marks'])}]**" if s['marks'] else ''
        alt = f" *(also accepted: {mark_notes(s['alt_accepted'])})*" if s['alt_accepted'] else ''
        t = f"{mark_notes(' '.join(s['step_text'].split()))}{alt}"
        if not notes:
            t = re.sub(r'\s*\*\[note: .*?\]\*', '', t).strip()
        out.append(f"{t}{mk}")
    return out


def XKEY(r):
    """One extract however many sets printed it: sets 2 and 3 reprint set 1's extract (same summary) with a new part or two."""
    c = CASES.get(r['case_id'], {})
    return (r['year'], r['exam'], re.sub(r'\W+', ' ', c.get('context', r['case_id'])).lower())


def pl(n, w):
    return f"{n} {w}{'' if n == 1 else 's'}"


def watch(ys, mined):
    k, n = len(ys), len(mined)
    if k == n:
        return 'high', f'asked in {k} of {n} mined years ({", ".join(ys)})'
    if k >= 2 or (ys and ys[-1] == mined[-1]):
        return 'medium', f'asked in {k} of {n} mined years ({", ".join(ys)})'
    return 'low', f'asked in {k} of {n} mined years ({", ".join(ys) or "none"})'


def idea_of(r, ch):
    for ru in RULES:
        if ru['chapter'] == ch and re.search(ru['regex'], r['stem'], re.I):
            return ru['idea']
    return 'Other short answers'


def quotes(r):
    """Lines the board quotes in a short-answer or extract stem; quoted titles are taken out first, so the words between
    two titles are never read as a quotation."""
    if FORM.get(r['q_no']) == 'long':
        return []
    st = r['stem']
    for t in sorted(set(CHNAME.values()) | {'The Lost Spring', 'Last Lesson'}, key=len, reverse=True):
        st = re.sub(r"[“\"‘']\s*%s\s*[”\"’']" % re.escape(t), ' ', st, flags=re.I)
    out = []
    for m in re.finditer(r"(?<![A-Za-z])[“\"‘']((?:[^“”\"‘’']|'(?=[a-z])){18,}?)[”\"’'](?![a-z])", st):
        q = m.group(1).strip(' .,')
        if len(q.split()) >= 4:
            out.append(q)
    return out


def build(ch):
    name, book, no = CHNAME[ch], BOOK[ch], BOOKNO[ch]
    rows = [r for r in I if in_ch(r, ch) and r['rel'] == 'origin' and r['q_no'] in FORM]
    if any(r['vi_alt'] == 'y' for r in rows) or any(r['syllabus_status'] not in ('IN', '') for r in rows):
        raise SystemExit('REFUSED: a visually-impaired or deleted-syllabus row reached the chapter; check the vault')
    allpapers = sorted({r['paper_id'] for r in I if r['exam'] != 'SQP'})
    mined = sorted({r['year'] for r in I if r['exam'] != 'SQP'})
    withscheme = sorted({BY[s['instance_id']]['year'] for s in S if s['instance_id'] in BY and BY[s['instance_id']]['exam'] != 'SQP'})
    ppy = collections.Counter(BY_P[p]['year'] for p in allpapers)
    board = [r for r in rows if r['exam'] != 'SQP']
    used = []
    fname = f"English {book} Ch {no:02d} {name}"
    P = []
    w = P.append
    w(f"# English Core · {book} Chapter {no} · {name} · Chapter Pack\n")
    w(f"*Built by the Mining Instructor on {TODAY}; every number computed by `instructor/tools/build_eng_pack.py` from the English vault "
      f"`{os.path.basename(SRC.get('file', ''))}` (repository {SRC.get('repository', '')}, branch `{SRC.get('branch', '')}`). "
      f"Based on {len(mined)} mined board years ({', '.join(mined)}), {len(allpapers)} board papers (main and compartment sets), plus the 2026-27 sample paper. "
      f"Marking-scheme lines are mined for {', '.join(withscheme)} and the sample paper; the {', '.join(y for y in mined if y not in withscheme) or 'none'} schemes are still being mined, "
      f"so those questions are counted and shown without scheme lines. Question text and scheme lines are the vault's, word for word; "
      f"the Pack leaves out the miner's reading notes on scheme lines (the Bank keeps them, as *[note: …]*); (sic) marks a misprint kept as printed. "
      f"The idea groups of the short answers are the instructor's (keyword rules in `instructor/packs/ENG-rules.csv`), not the board's.*\n")
    w("**How to read the counts.** A question is counted once however many sets printed it (sets 2 and 3 of a series reprint most of set 1 and add a few new questions); "
      "a long answer on two texts counts in both chapters. Almost every literature question sits inside a choice (one extract of two, five short answers of six, one long answer of two), "
      "so the marks below are marks *on offer* in a paper, not marks she must write.\n")
    w("**Extracts:** the paper prints the extract in full; the vault keeps only the miner's summary of it, shown in italics. Read the extract in the book at the place the summary names.\n")
    w("**English has no mock reserve yet** (none asked for): nothing here is held back. Every question quoted is written to `instructor/ledgers/pack_used.csv`, so a future reserve leaves it out.\n")

    # ---- at a glance
    w("## The chapter at a glance\n")
    w("| Year | Papers mined | Papers that ask it | Extracts (6) | Short answers (2) | Long answers (5) | Marks on offer per paper |")
    w("|---|---|---|---|---|---|---|")
    for y in mined:
        ry = [r for r in board if r['year'] == y]
        pp = papers_of(ry)
        ex = len({XKEY(r) for r in ry if FORM[r['q_no']] == 'extract'})
        sa = sum(1 for r in ry if FORM[r['q_no']] == 'short')
        la = sum(1 for r in ry if FORM[r['q_no']] == 'long')
        onoffer = sum(marks(c) for r in ry for c in COPIES[r['instance_id']] if c['exam'] != 'SQP')
        w(f"| {y} | {ppy[y]} | {len(pp)} | {ex} | {sa} | {la} | {onoffer / ppy[y]:.1f} |")
    sq = [r for r in rows if r['exam'] == 'SQP']
    w("")
    w(f"**In all:** asked {len({XKEY(r) if r['case_id'] else r['instance_id'] for r in board})} times in {len(years_of(board))} of {len(mined)} mined years "
      f"({', '.join(years_of(board))}), in {len(papers_of(board))} of {len(allpapers)} papers"
      + (f"; the 2026-27 sample paper asks it too ({', '.join(label(r) for r in sq)})." if sq else "; the 2026-27 sample paper does not ask it."))
    two = [r for r in board if FORM[r['q_no']] == 'long']
    w(f"**Long answers:** {sum(1 for r in two if 'also_chapter' in (r['extra'] or ''))} of {len(two)} long answers on this chapter pair it with another text; "
      f"the board's long answer is a comparison, so learn it beside its partners (list in the long-answer section).")
    cv = collections.Counter(re.split(r'[;]', r['command_verb'])[0].strip() for r in board if r['command_verb'])
    if cv and cv.most_common(1)[0][1] > 1:
        w(f"**Most-asked command words:** " + ', '.join(f'"{k}" ({v})' for k, v in cv.most_common(6) if v > 1) + ".")
    # the Q10 scheme's split, computed from the scheme lines
    split = collections.Counter()
    for r in board:
        if FORM[r['q_no']] in ('short', 'long'):
            ks = tuple((s['step_kind'], fm(s['marks'])) for s in STEPS.get(r['instance_id'], []) if s['marks'] and s['step_kind'] in ('content', 'accuracy'))
            if ks:
                split[(FORM[r['q_no']], ks)] += 1
    for f in ('short', 'long'):
        best = [(k, v) for k, v in split.items() if k[0] == f]
        if best:
            (_, ks), v = max(best, key=lambda kv: kv[1]); tot = sum(v for _, v in best)
            parts = ' + '.join(f"{'Content' if k == 'content' else 'Expression'} {m}" for k, m in ks)
            w(f"**How the scheme splits a {f} answer:** {parts}, on {v} of {tot} {f} answers with scheme lines. Expression = grammar, spelling, punctuation, organisation and coherence (the scheme's words).")
    w("")

    # ---- extracts
    ex = [r for r in rows if FORM[r['q_no']] == 'extract']
    cases = collections.OrderedDict()
    for r in sorted(ex, key=lambda r: (-int(r['year']), r['paper_id'], r['part'])):
        cases.setdefault(XKEY(r), []).append(r)
    w(f"## 1. {FORMNAME['extract']}\n")
    if not cases:
        w(f"Not asked as an extract in the mined years ({', '.join(mined)}).\n")
    else:
        ys = years_of(ex)
        w(f"1. **Weight:** {len(cases)} extracts in {len(ys)} of {len(mined)} mined years ({', '.join(ys)}), in {len(papers_of(ex))} of {len(allpapers)} papers, {len(ex)} parts.")
        tc = collections.Counter(QTYPE.get(r['q_type'], r['q_type']) for r in ex)
        w(f"2. **The parts the board sets** (all extracts): " + ', '.join(f'{k} {v}' for k, v in tc.most_common()) + ".")
        cvx = collections.Counter(re.split(r';', r['command_verb'])[0].strip() for r in ex if r['command_verb'])
        w(f"3. **The board's words:** " + ', '.join(f'"{k}" ({v})' for k, v in cvx.most_common(6)) + ".")
        w("4. **The extracts asked** (newest first; the miner's summary; each part's type):")
        for cid, rs in cases.items():
            c = CASES.get(rs[0]['case_id'], {})
            w(f"    - **{label(rs[0]).rsplit('(', 1)[0]}** ({pl(len(papers_of(rs)), 'paper')}): *{short(c.get('context', ''), 260)}* Parts: "
              + ', '.join(QTYPE.get(r['q_type'], r['q_type']) for r in rs) + ".")
        mk = [cid for cid, rs in cases.items() if all(STEPS.get(r['instance_id']) for r in rs)]
        wy, why = watch(ys, mined)
        if mk:
            rs = cases[mk[0]]
            w(f"5. **Model extract:** {label(rs[0]).rsplit('(', 1)[0]}, every part with its scheme line (read the extract in the book: *{short(CASES[rs[0]['case_id']]['context'], 200)}*)")
            for r in rs:
                used.append(r['instance_id'])
                tag = f"({r['part']})" if r['paper_id'] == rs[0]['paper_id'] else f"{label(r)}, a new part in that set:"
                w(f"    - {tag} [{fm(marks(r))}] {qtext(r)}")
                for l in scheme(r, False):
                    w(f"        - {l}")
        else:
            w(f"5. **Model extract:** none with scheme lines yet (the {', '.join(y for y in mined if y not in withscheme)} schemes are still being mined).")
        w(f"6. **2027 watch:** {wy} ({why}). *Watch rule (the instructor's): high = asked in every mined year; medium = in two, or in the newest; low = otherwise.*")
        w("7. **Every extract part with its scheme line:** in the Bank.\n")
        for cid in cases:
            used.extend(r['instance_id'] for r in cases[cid])

    # ---- short answers by idea
    sa = [r for r in rows if FORM[r['q_no']] == 'short']
    w(f"## 2. {FORMNAME['short']}\n")
    groups = collections.OrderedDict((ru['idea'], []) for ru in RULES if ru['chapter'] == ch)
    groups['Other short answers'] = []
    for r in sa:
        groups[idea_of(r, ch)].append(r)
    gstats = []
    for n, (idea, rs) in enumerate([(k, v) for k, v in groups.items() if v or k != 'Other short answers'], 1):
        rs.sort(key=lambda r: (-int(r['year']), r['exam'] == 'COMPT', r['paper_id']))
        b = [r for r in rs if r['exam'] != 'SQP']
        ys = years_of(b)
        w(f"### 2.{n} {idea}\n")
        if not rs:
            w(f"Not asked as a short answer in the mined years ({', '.join(mined)}).\n"); continue
        gstats.append((idea, len(rs)))
        sq = [r for r in rs if r['exam'] == 'SQP']
        w(f"1. **Weight:** asked {pl(len(b), "time")} in {len(ys)} of {len(mined)} mined years ({', '.join(ys)}), in {len(papers_of(b))} of {len(allpapers)} papers, "
          f"{fm(sum(marks(r) for r in b))} marks in all" + (f"; sample paper: {len(sq)}" if sq else '') + ".")
        cvi = collections.Counter(re.split(r';', r['command_verb'])[0].strip() for r in rs if r['command_verb'])
        w(f"2. **The board's words:** " + ', '.join(f'"{k}" ({v})' for k, v in cvi.most_common(4)) + ".")
        wsch = [r for r in rs if STEPS.get(r['instance_id'])]
        w("3. **Value points** (the scheme's content lines, word for word; Expression is the other mark):")
        for r in wsch[:4]:
            ct = [l for s, l in zip(STEPS[r['instance_id']], scheme(r, False)) if s['step_kind'] != 'accuracy']
            w(f"    - {label(r)}: " + ' · '.join(ct))
        if not wsch:
            w("    - no scheme lines yet (those years' schemes are still being mined).")
        w(f"4. **Every asking** (newest first):")
        for r in rs:
            used.append(r['instance_id'])
            cp = len(COPIES[r['instance_id']]) - 1
            w(f"    - {label(r)}: {qtext(r, 190)}" + (f" *(also in {cp} other set{'s' if cp > 1 else ''})*" if cp else ''))
        if wsch:
            m = wsch[0]
            w(f"5. **Model question:** {label(m)} [{fm(marks(m))}]: {qtext(m)}")
            for l in scheme(m, False):
                w(f"    - {l}")
        else:
            w("5. **Model question:** none with scheme lines yet.")
        wy, why = watch(ys, mined)
        w(f"6. **2027 watch:** {wy} ({why}).\n")

    # ---- long answers
    la = [r for r in rows if FORM[r['q_no']] == 'long']
    la.sort(key=lambda r: (-int(r['year']), r['exam'] == 'COMPT', r['paper_id']))
    w(f"## 3. {FORMNAME['long']}\n")
    if not la:
        w(f"Not asked as a long answer in the mined years ({', '.join(mined)}).\n")
    else:
        b = [r for r in la if r['exam'] != 'SQP']; ys = years_of(b)
        w(f"1. **Weight:** asked {pl(len(b), "time")} in {len(ys)} of {len(mined)} mined years ({', '.join(ys)}), in {len(papers_of(b))} of {len(allpapers)} papers.")
        partner = collections.Counter()
        for r in la:
            oth = [r['chapter']] + re.findall(r'\d\d', (re.search(r'also_chapter=([^;]*)', r['extra'] or '') or [None, ''])[1])
            for c in oth:
                if c != ch:
                    partner[CHNAME[c]] += 1
        w(f"2. **Paired with:** " + ', '.join(f'{k} ({v})' for k, v in partner.most_common()) + (f"; on this text alone: {sum(1 for r in la if 'also_chapter' not in (r['extra'] or '') and r['chapter'] == ch)}." if la else ''))
        forms = collections.Counter()
        for r in la:
            s = r['stem'].lower()
            f = next((k for k in ('speech', 'article', 'interview', 'oral presentation', 'letter', 'diary', 'blog', 'debate', 'dialogue', 'discussion') if k in s), 'analyse, compare or discuss')
            forms[f] += 1
        w(f"3. **The forms it takes:** " + ', '.join(f'{k} ({v})' for k, v in forms.most_common()) + ".")
        each = sum(1 for r in la for s in STEPS.get(r['instance_id'], []) if re.search(r'each text|both (the )?texts|from each', s['step_text'], re.I))
        withs = sum(1 for r in la if STEPS.get(r['instance_id']))
        w(f"4. **Traps:** {each} of the {withs} long answers with scheme lines ask for a point from each text (the scheme's words, e.g. \"at least one point from each text\"); a one-text answer loses content marks.")
        w("5. **Every asking** (newest first):")
        for r in la:
            used.append(r['instance_id'])
            cp = len(COPIES[r['instance_id']]) - 1
            w(f"    - {label(r)}: {qtext(r, 230)}" + (f" *(also in {cp} other set{'s' if cp > 1 else ''})*" if cp else ''))
        wsch = [r for r in la if STEPS.get(r['instance_id'])]
        if wsch:
            m = wsch[0]
            w(f"6. **Model question:** {label(m)} [5]: {qtext(m)}")
            for l in scheme(m, False):
                w(f"    - {l}")
        wy, why = watch(ys, mined)
        w(f"7. **2027 watch:** {wy} ({why}).\n")

    # ---- the lines the board quotes
    qs = collections.defaultdict(list)
    for r in rows:
        for q in quotes(r):
            qs[re.sub(r'\W+', ' ', q.lower()).strip()].append((q, r))
    w("## 4. The lines the board quotes (from the question stems; lock these)\n")
    if qs:
        for k, v in sorted(qs.items(), key=lambda kv: (-len({r['instance_id'] for _, r in kv[1]}), kv[0]))[:14]:
            labs = sorted({label(r) for _, r in v}, reverse=True)
            w(f"- “{v[0][0]}” — {len(labs)} question{'s' if len(labs) > 1 else ''}: {', '.join(labs[:4])}{' …' if len(labs) > 4 else ''}")
    else:
        w("No quoted line in the stems of the mined years.")
    w("")
    if gstats:
        w("## 5. Ranked for revision (short-answer ideas by times asked)\n")
        for idea, k in sorted(gstats, key=lambda x: -x[1]):
            w(f"- {idea}: {k}")
        w("")
    w(f"*NCERT lines: the Flamingo PDF is not in a repository, so the book's own lines and page numbers are not quoted here (MI-00 D12); the lines above are the board's own quotations.*")
    pack_txt = '\n'.join(P) + '\n'

    # ---- the Bank
    Bk = [f"# English Core · {book} Chapter {no} · {name} · Chapter Bank\n",
          f"*Every board question on the chapter in the mined years ({', '.join(mined)}) and the 2026-27 sample paper, with its scheme lines word for word where the scheme is mined "
          f"({', '.join(withscheme)} and the sample paper); built {TODAY} by `instructor/tools/build_eng_pack.py`. Text in *[note: …]* is the miner's reading note; (sic) a misprint kept as printed.*\n"]
    for f in ('extract', 'short', 'long'):
        rs = [r for r in rows if FORM[r['q_no']] == f]
        rs.sort(key=lambda r: (-int(r['year']) if r['exam'] != 'SQP' else -9999, r['exam'] == 'COMPT', r['paper_id'], r['part']))
        Bk.append(f"## {FORMNAME[f]}\n")
        if not rs:
            Bk.append("None in the mined years.\n"); continue
        last = None
        for r in rs:
            if f == 'extract' and XKEY(r) != last:
                last = XKEY(r)
                Bk.append(f"### {label(r).rsplit('(', 1)[0]} ({pl(len(papers_of([x for x in rs if XKEY(x) == last])), 'paper')})\n")
                Bk.append(f"*Extract (miner's summary): {CASES.get(r['case_id'], {}).get('context', '')}*\n")
            if f == 'short':
                head = f"[{idea_of(r, ch)}] "
            else:
                head = ''
            cp = len(COPIES[r['instance_id']]) - 1
            Bk.append(f"- **{label(r)} [{fm(marks(r))}]** {head}{qtext(r)}" + (f" *(also in {cp} other set{'s' if cp > 1 else ''})*" if cp else ''))
            sc = scheme(r)
            if sc:
                for l in sc:
                    Bk.append(f"    - {l}")
            else:
                Bk.append(f"    - *scheme not mined yet ({r['year']} schemes are being mined)*" if r['year'] not in withscheme else "    - *no scheme line in the vault*")
            used.append(r['instance_id'])
        Bk.append("")
    bank_txt = '\n'.join(Bk) + '\n'
    return fname, pack_txt, bank_txt, used, rows


def gate(pack, bank, used, rows):
    out = []
    bad = [u for u in used if u not in BY]
    out.append(('every quoted uid real', not bad, ', '.join(bad[:5])))
    out.append(('every chapter question is in the Bank', all(label(r) in bank for r in rows), ''))
    out.append(('no "never asked"', 'never asked' not in (pack + bank).lower(), ''))
    out.append(('no deleted-syllabus or VI item', all(BY[u]['syllabus_status'] in ('IN', '') and BY[u]['vi_alt'] != 'y' for u in used), ''))
    figs = [u for u in used if BY[u]['has_figure'] == 'y']
    out.append(('no figure question', not figs, ', '.join(figs[:5])))
    lines = [l for l in pack.splitlines() if l.startswith('1. **Weight')]
    out.append(('every count carries its base', all(' of ' in l for l in lines), ''))
    kb = len(pack.encode()) / 1024
    out.append((f'Pack size {kb:.1f} KB (about 30 KB)', kb <= 34, ''))
    for n, ok, m in out:
        print(('PASS ' if ok else 'FAIL ') + n + (': ' + m if m else ''))
    return all(ok for _, ok, _ in out)


BY_P = {}
for r in I:
    BY_P.setdefault(r['paper_id'], r)

if __name__ == '__main__':
    prev = list(csv.reader(open(LEDGER)))
    have = {(r[1], r[2]) for r in prev[1:]}
    allok = True
    for ch in CHS:
        fname, pk, bk, used, rows = build(ch)
        ok = gate(pk, bk, used, rows)
        allok &= ok
        if not ok:
            print('GATE FAIL', fname); continue
        open(os.path.join(ROOT, 'packs', fname + ' Chapter Pack.md'), 'w').write(pk)
        open(os.path.join(ROOT, 'packs', fname + ' Chapter Bank.md'), 'w').write(bk)
        tag = f"English {BOOK[ch]} Ch {BOOKNO[ch]:02d}"
        new = [u for u in dict.fromkeys(used) if (tag, u) not in have]
        with open(LEDGER, 'a', newline='') as f:
            wtr = csv.writer(f)
            for u in new:
                wtr.writerow([TODAY, tag, u])
        print(f'PACK GATE PASS {fname}: Pack {len(pk.encode()) / 1024:.1f} KB, Bank {len(bk.encode()) / 1024:.1f} KB, {len(set(used))} uids ({len(new)} new in pack_used.csv)')
    sys.exit(0 if allok else 1)
