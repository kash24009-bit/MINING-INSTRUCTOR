"""Chapter Pack and Chapter Bank builder (INSTRUCTOR.md §6.1, MI-07).
Every number is computed here from the vault (read through its own kit, ERRATA applied).
Usage: python3 instructor/tools/pack.py PHY 01 "Electric Charges and Fields"
Needs: instructor/packs/<SUB>-CH<nn>-ideas.csv (the idea map) and instructor/ledgers/reserve.csv."""
import csv, os, re, sys
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from mi import load_table

SUBJ = {'PHY': 'Physics', 'MAT': 'Maths', 'CHE': 'Chemistry'}
TWIST = {'MCQ': 'MCQ', 'AR': 'assertion–reason', 'NUM': 'numerical', 'DRV': 'derivation / show that', 'DEF': 'define or state',
         'CON': 'explain or give reason', 'DGM': 'draw', 'GRF': 'graph', 'PRD': 'predict how it changes', 'CMP': 'compare or distinguish',
         'APP': 'application', 'PRF': 'proof', 'CNV': 'conversion', 'RXN': 'reaction / product', 'STR': 'structure',
         'DST': 'distinguishing test', 'ORD': 'arrange in order', 'NRX': 'named reaction'}
STEPS = {}
BYID = {}
TODAY = '2026-12-07'
NOTE = {'PHY': '; the 2022 papers were Term 2 and compartment papers without it'}


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def fmt(x):
    return str(int(x)) if abs(x - round(x)) < 1e-9 else f"{x:g}"


def sqp_name(year):
    y = int(year)
    return f"SQP {y-1}-{str(y)[-2:]}"


def label(r):
    q = f"Q{r['q_no']}" + (" OR" if r['side'] == 'B' else "") + (f"({r['part']})" if r['part'] else "")
    if r['exam'] == 'SQP':
        return f"{sqp_name(r['year'])} · {q}"
    if r['exam'] == 'COMPT':
        return f"Compartment {r['year']} · {r['paper_code']} · {q}"
    if r['exam'] == 'T2':
        return f"Board {r['year']} Term 2 · {r['paper_code']} · {q}"
    return f"Board {r['year']} · {r['paper_code']} · {q}"


def marks(r):
    # a part's own marks: printed for the part, else the sum of its scheme lines, else (a whole question) the printed marks
    if r['marks_part']:
        return fnum(r['marks_part'])
    if r['part'] and r['rel'] != 'origin' and r['rel_to'] in BYID:  # a copy in another set: its original's marks
        return marks(BYID[r['rel_to']])
    if r['part'] and STEPS.get(r['instance_id']):
        return sum(fnum(x['marks']) for x in STEPS[r['instance_id']])
    return fnum(r['q_marks_printed'])


def clean(t):
    return re.sub(r'\s+', ' ', (t or '')).strip()


def build(sub, ch, chname):
    I = load_table(sub, 'l1/INSTANCES.csv')
    SA = load_table(sub, 'l1/STEP-AWARDS.csv')
    CL = {r['instance_id']: r for r in load_table(sub, 'j/CLASSIFY.csv')}
    RG = {r['code']: r for r in load_table(sub, 'j/REGISTRY.csv')}
    FG = defaultdict(list)
    for r in load_table(sub, 'l1/FIGURES.csv'):
        FG[r['instance_id']].append(r)
    CA = {r['case_id']: r for r in load_table(sub, 'l1/CASES.csv')}
    steps = defaultdict(list)
    for s in SA:
        steps[s['instance_id']].append(s)
    for k in steps:
        steps[k].sort(key=lambda s: fnum(s['step_no']))
    STEPS.clear(); STEPS.update(steps)
    BYID.clear(); BYID.update({r['instance_id']: r for r in I})
    if sub == 'MAT':
        TWIST['NUM'] = 'evaluate or solve'
    res = {r['uid'] for r in csv.DictReader(open(os.path.join(ROOT, 'instructor/ledgers/reserve.csv'), encoding='utf-8')) if r['subject'] == sub}
    ideas = list(csv.DictReader(open(os.path.join(ROOT, f'instructor/packs/{sub}-CH{ch}-ideas.csv'), encoding='utf-8')))
    code2idea = {c: int(r['idea_no']) for r in ideas for c in (r.get('codes') or '').split()}
    kw_rules = [(int(r['idea_no']), set((r.get('topics') or '').split()), re.compile(r['keywords'], re.I) if (r.get('keywords') or '').strip() else None) for r in ideas]
    chance = {}
    ap = os.path.join(ROOT, f'analysis/{sub}/chapters/CH{ch}.md')
    if os.path.exists(ap):
        for ln in open(ap, encoding='utf-8'):
            m = re.match(r'\|\s*\d+\s*\|\s*(\S+-\d+-\d+)\s.*?\|\s*(\d+)%\s*\|', ln)
            if m:
                chance[m.group(1)] = int(m.group(2))

    def is_vi(r):
        return r.get('vi_alt') == 'y'

    def vi_paper(r):  # the visually-impaired paper: its rows count as askings, but it is never a paper she sits
        return '/B' in r['paper_code']

    copies = defaultdict(list)  # origin uid -> its shuffle rows (the same question in other sets)
    for r in I:
        if r['rel'] != 'origin' and r['rel_to']:
            copies[r['rel_to']].append(r)

    def reserved(r):
        return r['instance_id'] in res or any(c['instance_id'] in res for c in copies[r['instance_id']])

    def regular(r):  # the question reached a regular candidate (a regular paper holds it or a copy of it)
        return not vi_paper(r) or any(not vi_paper(c) for c in copies[r['instance_id']])

    def show(r):  # label a question by a regular set where it appears
        if not vi_paper(r):
            return label(r)
        for c in sorted(copies[r['instance_id']], key=lambda c: c['paper_code']):
            if not vi_paper(c):
                return label(c)
        return label(r) + ' (VI paper)'

    allch = [r for r in I if r['chapter'] == ch and not is_vi(r)]
    board = [r for r in allch if r['exam'] in ('MAIN', 'COMPT', 'T2')]
    origin = [r for r in allch if r['rel'] == 'origin']
    code = lambda r: CL.get(r['instance_id'], {}).get('code', '')
    # rows of every board paper in the vault (for the base)
    papers_all = {r['paper_id'] for r in I if r['exam'] in ('MAIN', 'COMPT', 'T2') and not vi_paper(r)}
    years_all = sorted({r['year'] for r in I if r['exam'] in ('MAIN', 'COMPT', 'T2')})
    years_ch = sorted({r['year'] for r in board})
    papers_ch = {r['paper_id'] for r in board if not vi_paper(r)}
    sqps = sorted({r['year'] for r in allch if r['exam'] == 'SQP'})
    used = []

    def quote_ok(r):
        return not reserved(r) and r['rel'] == 'origin' and r['syllabus_status'] == 'IN'

    def sets_of(uids_origin):
        # papers carrying an origin row or one of its shuffles
        ids = set(uids_origin)
        return {r['paper_id'] for r in board if (r['instance_id'] in ids or r['rel_to'] in ids) and not vi_paper(r)}

    # chapter weight per main paper, OR options counted once (side B left out)
    per_paper = defaultdict(float)
    per_or = defaultdict(float)
    for r in board:
        if r['exam'] != 'MAIN' or vi_paper(r):
            continue
        if r['side'] == 'B':
            per_or[r['paper_id']] += marks(r)
        else:
            per_paper[r['paper_id']] += marks(r)
    by_year = defaultdict(list)
    for r in I:  # every regular main paper of the year, with or without this chapter
        if r['exam'] == 'MAIN' and not vi_paper(r) and r['year'] in years_ch:
            by_year[r['year']].append(r['paper_id'])
    weight = []
    for y in sorted(by_year):
        ps = sorted(set(by_year[y]))
        avg = sum(per_paper[p] for p in ps) / len(ps)
        aor = sum(per_or[p] for p in ps) / len(ps)
        weight.append(f"{y}: {fmt(round(avg, 1))} marks a paper" + (f" + {fmt(round(aor, 1))} in OR options" if aor else "") + f" ({len(ps)} papers)")

    # per idea data
    D = defaultdict(list)
    other = []
    def place(r):
        i = code2idea.get(code(r))
        if i:
            return i
        txt = clean(r['stem']) + ' ' + clean(r['options']) + ' ' + ' '.join(clean(x['step_text']) for x in steps[r['instance_id']])
        for n, tps, rx in kw_rules:  # keyword ideas first, inside their topics
            if rx and (not tps or r['topic_id'] in tps) and rx.search(txt):
                return n
        for n, tps, rx in kw_rules:  # then the topic's catch-all idea
            if not rx and r['topic_id'] in tps:
                return n
        return None

    for r in origin:
        i = place(r)
        (D[i] if i else other).append(r)

    out = []
    w = out.append
    n_res_ch = sum(1 for r in origin if reserved(r))
    w(f"# {SUBJ[sub]} · Chapter {int(ch)} · {chname} · Chapter Pack")
    w("")
    src = open(os.path.join(ROOT, f'work/vaults/{sub}/SOURCE.txt')).read()
    bno = re.search(r'VAULT-B(\d+)', src).group(1)
    w(f"*For Professor {SUBJ[sub]}. Built by the Mining Instructor on Mon 7 Dec 2026 from the mined vault (batch {bno}). "
      f"Every number below is computed from the vault by code. Question text and scheme lines are copied word for word; anything the instructor wrote itself is marked. Taught in NCERT order: when you reach §{int(ch)}.x, Pack §{int(ch)}.x is here.*")
    w("")
    w("## Header")
    yr_txt = years_all[0] if len(years_all) == 1 else f"{years_all[0]}–{years_all[-1]}"
    w(f"- **Based on {len(years_all)} mined board year{'s' if len(years_all) != 1 else ''} ({yr_txt}), {len(papers_all)} board papers (main and compartment, every set).** "
      f"This chapter appears in {len(years_ch)} of them ({', '.join(years_ch)}){NOTE.get(sub, '')}, in {len(papers_ch)} papers; "
      f"plus the sample papers {', '.join(sqp_name(y) for y in sqps)}.")
    w(f"- **Weight (regular main papers, average marks of this chapter per paper; the side of an internal choice you may skip is shown apart as \"in OR options\"):** " + " · ".join(weight) + ".")
    tc = Counter(r['q_type'] for r in origin if r['exam'] != 'SQP' and regular(r))
    w("- **Most-asked question types (board askings, OR options included):** " + " · ".join(f"{TWIST.get(t, t)} {n}" for t, n in tc.most_common(6)) + ".")
    top = sorted(((len([r for r in D[int(x['idea_no'])] if r['exam'] != 'SQP' and regular(r)]), x) for x in ideas), key=lambda t: -t[0])[:6]
    w("- **Most-asked ideas:** " + " · ".join(f"{x['idea']} ({n})" for n, x in top) + ".")
    zero = [x['idea'] for x in ideas if not [r for r in D[int(x['idea_no'])] if r['exam'] != 'SQP' and regular(r)]]
    w("- **Not asked in the mined board years (" + ", ".join(years_ch) + "):** " + ("; ".join(zero) if zero else "every idea below has been asked at least once") + ".")
    if res:
        rp = sorted({(r['year'], r['series']) for r in csv.DictReader(open(os.path.join(ROOT, 'instructor/ledgers/reserve.csv'), encoding='utf-8')) if r['subject'] == sub})
        w(f"- **Reserved for mocks: don't use.** {n_res_ch} questions of this chapter sit in the {len(rp)} reserved board papers ({', '.join(y + ' ' + s_ for y, s_ in rp)}). They are counted in every number here and never quoted.")
    else:
        w(f"- **Mock reserve:** none yet for {SUBJ[sub]}. Only one board year is mined, so this Pack quotes the 2026 papers (MI-00 D11); every quoted question is logged and kept out of the future reserve, which will take the newest papers no Pack has quoted.")
    if not any(code(r) in code2idea for r in origin):
        w("- **How questions were placed under ideas:** this subject's pattern phase has not run yet, so the instructor placed each question by its syllabus topic and the words of its question and scheme. If a question sits under the wrong idea, say so in an ORDER `need:` line and the next build fixes it.")
    w("- **Star lines and NCERT exercises:** the NCERT PDF is not yet in a repository, so NCERT page anchors are not mapped (MI-00 D12). Section numbers follow the rationalised NCERT printing; your own NCERT copy wins if a number differs.")
    w("- **VI paper** = CBSE's paper for visually-impaired candidates: its own questions are real board questions but no regular candidate sat them, so they are counted apart (\"+n only in the VI paper\").")
    if not chance:
        w("- **2027 watch:** not estimated yet: with one mined year there is nothing to backtest. Where an idea is in the 2026-27 sample paper, its line says so: that is the paper the board tends to follow. Probabilities, not promises: no idea is ever skipped.")
    else:
        w("- **How to read a 2027 watch line:** the chance is the backtested preview chance of the pattern appearing (tested on 2024, 2025, 2026); high ≥ 45%, medium 30–44%, low below 30%. Probabilities, not promises: no idea is ever skipped for a low line.")
    w("")

    sec_done = None
    for x in ideas:
        n = int(x['idea_no'])
        rows = D[n]
        if x['section'] != sec_done:
            sec_done = x['section']
            w(f"## §{x['section']} {x['section_name']}")
            w("")
        brd = [r for r in rows if r['exam'] != 'SQP' and regular(r)]
        vio = [r for r in rows if r['exam'] != 'SQP' and not regular(r)]
        sq = [r for r in rows if r['exam'] == 'SQP']
        yrs = sorted({r['year'] for r in brd})
        st = sets_of([r['instance_id'] for r in brd])
        mk = sum(marks(r) for r in brd if r['side'] != 'B') or sum(marks(r) for r in brd)
        w(f"### Idea {n} · {x['idea']}")
        ch_ = [chance[c] for c in x['codes'].split() if c in chance]
        hi = max(ch_) if ch_ else None
        watch = (f" · **2027 watch: {'high' if hi >= 45 else 'medium' if hi >= 30 else 'low'}** ({hi}%, preview backtest)" if hi is not None
                 else (" · **2027 watch: not estimated yet** (one mined year" + ("; it is in the 2026-27 sample paper, the paper the board tends to follow" if any(r['exam'] == 'SQP' and r['year'] == '2027' for r in rows) else "") + ")" if len(years_ch) < 2
                       else " · **2027 watch: low** (no backtested chance yet)"))
        if brd:
            w(f"- **Weight:** asked {len(brd)}× in {len(yrs)} of {len(years_ch)} years ({', '.join(yrs)}) · {len(st)} paper{'s' if len(st) != 1 else ''} with the sets · {fmt(mk)} mark{'s' if mk != 1 else ''}"
              + (f" · +{len(vio)} only in the VI paper" if vio else "") + (f" · sample papers {len(sq)}" if sq else "") + watch + ".")
        else:
            w(f"- **Weight:** not asked in the regular board papers of the mined years ({', '.join(years_ch)})" + (f" · {len(vio)} only in the VI paper" if vio else "") + (f" · sample papers {len(sq)} ({', '.join(sorted({label(r) for r in sq}))})" if sq else "") + watch + ".")
        verbs = Counter(clean(r['command_verb']).lower()[:60] for r in rows if clean(r['command_verb']) and r['q_type'] not in ('MCQ', 'AR'))
        nm = sum(1 for r in rows if r['q_type'] in ('MCQ', 'AR'))
        if verbs or nm:
            w("- **The board's words:** " + " · ".join([f"\"{v}\" ×{c}" for v, c in verbs.most_common(1)] + ([f"as an MCQ or assertion–reason stem ×{nm}"] if nm else [])) + ".")
        ok = [r for r in rows if quote_ok(r)]
        ok.sort(key=lambda r: (-(len(steps[r['instance_id']]) > 0), not regular(r), r['has_figure'] == 'y', -int(r['year']), -marks(r)))
        model = None
        for r in ok:
            if steps[r['instance_id']]:
                model = r
                break
        # twists
        tw = defaultdict(list)
        for r in sorted(ok, key=lambda r: (not regular(r), marks(r), -int(r['year']))):
            t = 'case-based' if r['case_id'] else TWIST.get(r['q_type'], r['q_type'])
            tw[t].append(r)
        alltypes = Counter(('case-based' if r['case_id'] else TWIST.get(r['q_type'], r['q_type'])) for r in rows)
        if alltypes:
            parts = []
            for j, (t, c) in enumerate(alltypes.most_common()):
                ex = tw.get(t)
                parts.append(f"{t} ×{c}" + ((f" (e.g. {show(ex[0])})" if ex else " (all reserved)") if j < 2 else ""))
                if ex and j < 2:
                    used.append(ex[0]['instance_id'])
            w("- **Twists:** " + " · ".join(parts) + ".")
        traps = []
        for c in x['codes'].split():
            t = clean(RG.get(c, {}).get('traps', ''))
            t = t[:150] + ('…' if len(t) > 150 else '')
            if t and t not in traps and not t.lower().startswith('no trap'):
                traps.append(t)
        w("- **Traps (from the schemes):** " + (" · ".join(traps[:1]) if traps else "no mark cut recorded in the mined schemes") + ".")
        cases = sorted({r['case_id'] for r in rows if r['case_id']})
        if cases:
            w("- **Case-passage source:** " + f"{show([r for r in rows if r['case_id']==cases[0]][0])}: \"{clean(CA.get(cases[0], {}).get('context',''))[:80]}…\" (NCERT paragraph not yet mapped).")
        if model:
            used.append(model['instance_id'])
            w(f"- **Model question** ({show(model)} · {fmt(marks(model))} mark{'s' if marks(model) != 1 else ''}), then its value points as the scheme awards them:")
            st_ = clean(model['stem'])
            w(f"  > {st_[:300]}" + (" … *(full text in the Bank)*" if len(st_) > 300 else ""))
            if clean(model['options']):
                w(f"  > Options: {clean(model['options'])}")
            for f in FG.get(model['instance_id'], [])[:1]:
                w(f"  > *[Figure in the paper: {clean(f['description'])[:160]}]*")
            for s in steps[model['instance_id']]:
                tx, al = clean(s['step_text']), clean(s['alt_accepted'])
                w(f"  - {tx[:180]}{'…' if len(tx) > 180 else ''} — **{fmt(fnum(s['marks']))}**" + (" *(an alternative is accepted: see the Bank)*" if al else ""))
        else:
            w("- **Model question:** every board question on this idea sits in a reserved mock paper (or has no printed scheme); none is quoted here.")
        # twin lineup: same code, unreserved, different papers
        best = Counter(code(r) for r in ok).most_common(1)
        if best:
            tws = [r for r in ok if code(r) == best[0][0]]
            tws = sorted(tws, key=lambda r: (not regular(r), -int(r['year'])))[:3]
            if len(tws) >= 2:
                w("- **Twin lineup (same pattern, compare in the Bank):** " + " ‖ ".join(f"{show(r)} ({fmt(marks(r))})" for r in tws) + ".")
                used.extend(r['instance_id'] for r in tws)
        w("")
    # chapter end
    w("## The whole chapter")
    lock = []
    for c, r in RG.items():
        if r['chapter'] == ch and r['status'] == 'VERIFIED' and r['q_type'] in ('DEF', 'DRV', 'DGM', 'GRF'):
            k = len([o for o in origin if code(o) == c and o['exam'] != 'SQP' and regular(o)])
            if k:
                lock.append((k, r['name']))
    lock.sort(key=lambda t: -t[0])
    if lock:
        w(f"**The lock list the board has actually asked, ranked by regular-paper askings ({years_ch[0]}–{years_ch[-1]}):** " + " · ".join(f"{nm} ({k})" for k, nm in lock[:14]) + ".")
    else:
        rk = sorted(((len([r for r in D[int(x['idea_no'])] if r['exam'] != 'SQP' and regular(r)]), x['idea']) for x in ideas), key=lambda t: -t[0])
        w(f"**Ideas ranked by regular-paper askings ({', '.join(years_ch)}):** " + " · ".join(f"{nm} ({k})" for k, nm in rk if k) + ".")
    w("")
    mcq = []
    for c, r in RG.items():
        if r['chapter'] == ch and r['status'] == 'VERIFIED' and r['q_type'] in ('MCQ', 'AR') and clean(r['traps']) and not clean(r['traps']).lower().startswith('no trap'):
            k = len([o for o in origin if code(o) == c])
            mcq.append((k, r['name'], clean(r['traps'])))
    mcq.sort(key=lambda t: -t[0])
    if mcq:
        w("**MCQ and assertion–reason traps the schemes record:** " + " · ".join(f"{nm}: {t}" for k, nm, t in mcq[:8]) + ".")
    else:
        w(f"**MCQ and assertion–reason:** {len([r for r in origin if r['q_type'] in ('MCQ', 'AR') and r['exam'] != 'SQP' and regular(r)])} board askings; the trap patterns (the wrong options the board favours) are written in the pattern phase, not yet run for {SUBJ[sub]}. Every one is in the Bank with its key.")
    w("")
    drv = sorted({RG[c]['name'] for c in RG if RG[c]['chapter'] == ch and RG[c]['q_type'] == 'DRV' and RG[c]['status'] == 'VERIFIED'})
    if drv:
        w("**Derivations the board has set (no syllabus limit is printed on them for 2026-27):** " + " · ".join(drv) + ".")
    syl = [r for r in load_table(sub, 'j/SYLLABUS.csv') if r['chapter'] == ch]
    lim = [r for r in syl if clean(r.get('limitation', ''))]
    if lim:
        w("**Syllabus limits for 2026-27:** " + " · ".join(f"{clean(r['topic'])}: {clean(r['limitation'])}" for r in lim) + ".")
    dl = [r for r in syl if r['status'] != 'IN']
    if dl:
        w("**Deleted or doubtful for 2026-27 (never taught from here):** " + " · ".join(f"{clean(r['topic'])} ({r['status']})" for r in dl) + ".")
    w("")
    tm = Counter((TWIST.get(r['q_type'], r['q_type']), fmt(fnum(r['q_marks_printed']))) for r in origin if r['exam'] != 'SQP' and regular(r))
    w("**Question types, by the marks of the question they sat in (regular board askings; a part of a 5-mark question counts under 5):** " + " · ".join(f"{t} in a {m}-mark question ×{n}" for (t, m), n in sorted(tm.items(), key=lambda kv: -kv[1])[:14]) + ".")
    if other:
        w("")
        w(f"*Rows not yet placed under an idea: {len(other)} (no verified pattern code yet); they are in the Bank.*")
    text = "\n".join(out) + "\n"
    name = f"packs/{SUBJ[sub]} Ch {ch} Chapter Pack.md"
    os.makedirs(os.path.join(ROOT, 'packs'), exist_ok=True)
    open(os.path.join(ROOT, name), 'w', encoding='utf-8').write(text)

    # Bank
    b = [f"# {SUBJ[sub]} · Chapter {int(ch)} · {chname} · Chapter Bank", "",
         "*Every usable board and sample-paper question of the chapter, by idea, with its scheme lines word for word. Reserved questions are listed by label only. For a Professor who asks for it.*", ""]
    for x in ideas + [{'idea_no': '0', 'idea': 'Not yet placed under an idea', 'section': '', 'section_name': ''}]:
        n = int(x['idea_no'])
        rows = D[n] if n else other
        if not rows:
            continue
        b.append(f"## Idea {n} · {x['idea']}" if n else f"## {x['idea']}")
        for r in sorted(rows, key=lambda r: (-int(r['year']), r['paper_code'], r['q_no'])):
            if reserved(r):
                b.append(f"- {show(r)} · reserved for mocks: don't use")
                continue
            if r['syllabus_status'] != 'IN':
                continue
            used.append(r['instance_id'])
            b.append(f"- **{show(r)}** · {fmt(marks(r))} mark(s) · {TWIST.get(r['q_type'], r['q_type'])}" + (" · figure in the paper" if r['has_figure'] == 'y' else ""))
            b.append(f"  > {clean(r['stem'])}" + (f" Options: {clean(r['options'])}" if clean(r['options']) else ""))
            for s in steps[r['instance_id']]:
                b.append(f"  - {clean(s['step_text'])} — {fmt(fnum(s['marks']))}" + (f" *(also accepted: {clean(s['alt_accepted'])})*" if clean(s['alt_accepted']) else ""))
        b.append("")
    bname = f"packs/{SUBJ[sub]} Ch {ch} Chapter Bank.md"
    open(os.path.join(ROOT, bname), 'w', encoding='utf-8').write("\n".join(b) + "\n")

    # pack_used ledger
    up = os.path.join(ROOT, 'instructor/ledgers/pack_used.csv')
    have = set()
    if os.path.exists(up):
        have = {(r['pack'], r['uid']) for r in csv.DictReader(open(up, encoding='utf-8'))}
    new = [u for u in dict.fromkeys(used) if (f"{sub} Ch {ch}", u) not in have]
    exists = os.path.exists(up)
    with open(up, 'a', newline='', encoding='utf-8') as f:
        wr = csv.writer(f)
        if not exists:
            wr.writerow(['date', 'pack', 'uid'])
        for u in new:
            wr.writerow([TODAY, f"{sub} Ch {ch}", u])
    # gate
    bad = [u for u in dict.fromkeys(used) if u in res]
    nev = len(re.findall(r'never asked', text, re.I))
    print(f"PACK {name}: {len(text.encode('utf-8'))} bytes · BANK {bname}: {len(chr(10).join(b).encode('utf-8'))} bytes · quoted {len(set(used))} uids · "
          f"reserved quoted: {len(bad)} · 'never asked': {nev} · unplaced rows: {len(other)}")
    return not bad and not nev


if __name__ == '__main__':
    ok = build(sys.argv[1], sys.argv[2], sys.argv[3])
    sys.exit(0 if ok else 1)
