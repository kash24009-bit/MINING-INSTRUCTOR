#!/usr/bin/env python3
"""build_pe_units.py - a Chapter Pack and a Chapter Bank for every PE (048) unit (MI-00 D18 · 6, MI-07, INSTRUCTOR.md 6.1), by code.
Everything quoted is the vault's (corrections applied). Questions that stand in her prediction papers or mocks are counted in every
weight and never quoted; near copies of them neither. In front stands the page "Priorities".
usage: python3 instructor/tools/build_pe_units.py [unit ...]   (01 to 10)"""
import collections, csv, json, os, re, sys
import pe_core as K, scheme_text as ST
V = K.V; FC = K.FC; TODAY = '2026-12-25'; YEARS = ('2023', '2024', '2025', '2026')
PLAN = json.load(open(os.path.join(K.ROOT, 'instructor/predictions/2027/pe-plan.json')))
SECRET = [q for q in K.QS if q.pid in PLAN['mocks'].values()] + [K.BY[u] for p in PLAN['papers'].values() for u in p]; SU = {q.uid for q in SECRET}
half = K.half; mk = lambda n: f'{half(n)} mark{"s" if n > 1 else ""}'; one = lambda t: re.sub(r'\s+', ' ', t or '').strip()
WORDS = dict(MCQ='MCQ', AR='assertion-reason', DEF='define, name', CON='explain', PRD='benefits, effects', TST='test: purpose, procedure', ASN='asana: procedure, benefits', CMP='compare', APP='apply to a case', NUM='calculate', DGM='draw', FIX='make a fixture', GRF='read a table')

def runs(t, n=5): w = re.findall(r'[a-z0-9]{2,}', re.sub(r'given below are.*?(?=assertion)|in the context of the.*$|\([^()]*\bsic\b[^()]*\)', ' ', t.lower())); return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)} or {tuple(w)}
import mend_pe_eng as _M                                     # the reader's relations: S = the same demand in the same or in other words
_REL = _M.relations('PHE')[0]; whole = lambda u: u in K.BY and len(K.BY[u].rows) == 1
def same_ask(u):
    """a one-part question whose whole demand a kept one-part question asks too, in the same or in other words"""
    return whole(u) and any(k == 'S' and x in SU and whole(x) for x, k in _REL[u].items())
KEPT = [runs(r['stem'] + ' ' + (r['options'] if r['q_type'] != 'AR' else '')) for q in SECRET for r in q.rows]
def copied(rows):
    """a part that reads like a part of a kept question: three fifths of its runs of five words stand there"""
    return any(len(a & b) >= .6 * min(len(a), len(b)) for r in rows for a in [runs(r['stem'] + ' ' + (r['options'] if r['q_type'] != 'AR' else ''))] for b in KEPT)
class Block:
    """one printed question, from 2022 Term 2 too"""
    def __init__(s, rows, q=None):
        s.rows, s.q = rows, q; r = rows[0]; s.pid, s.no, s.year, s.exam = r['paper_id'], r['q_no'], r['year'], r['exam']; s.uid = f'{s.pid}-Q{int(s.no):02d}'; s.sec = r['section']
        s.marks = q.marks if q else {'A': 2, 'B': 3, 'C': 4}[s.sec]; t = collections.Counter(x['topic_id'] or f'U-{x["chapter"]}' for x in rows); s.topics = t; s.topic = q.topic if q else t.most_common(1)[0][0]
        s.unit = rows[0]['chapter'] if not q else q.unit; s.free = s.uid not in SU and not (q and any(K.sim(q, x) >= K.SAME for x in SECRET)) and not copied(rows) and not same_ask(s.uid); s.type = r['q_type']; s.case = s.year != '2022' and s.sec == 'D'
        s.src = q.src if q else f"Board 2022 (Term 2{', compartment' if 'C' in s.pid.split('-')[1] else ''}) · 75 · Q{s.no}"; s.slip = next((K.AUDIT[x['instance_id']] for x in rows if x['instance_id'] in K.AUDIT), None)
    def text(s):
        rows = s.rows
        if all(x['part'].startswith('d') for x in rows):
            nz = lambda t: re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip(); st = full = one(re.sub(r'[()]', '', rows[0]['stem']))
            for x in rows[1:]:
                c = K.asked(x)
                if nz(c) not in nz(st) and nz(re.sub(r'[()]', '', x['stem'])) != nz(full): st += ' ' + c
            return [st]
        out = []
        for x in rows:
            t = one(x['stem']); t = ('OR ' if x['side'] == 'B' else '') + (f'({x["part"]}) ' if x['part'] and not re.search(rf'\({re.escape(x["part"])}\)', t) else '') + t; o = K.options(x)
            out.append(t + (' ' + ' · '.join(f'({k}) {v}' for k, v in o.items()) if o else ''))
        return out
    def figs(s): return [f['description'] for x in s.rows for f in V.figs.get(x['instance_id'], []) if f['printed_or_demanded'] == 'printed' and f['description']]
    def scheme(s):
        out = []; heads = set(); demand = all(x['part'].startswith('d') for x in s.rows)
        for x in s.rows:
            lab = ''
            if demand and K.asked(x) not in heads: out.append(f'*{K.asked(x)}*'); heads.add(K.asked(x))
            elif x['part'] and not demand: lab = f'({x["part"]}){" second choice" if x["side"] == "B" else ""} '
            om = K.options(x)
            for st in V.steps[x['instance_id']]:
                t = ST.plain(one(ST.strip(st['step_text']))); t = re.sub(r'^\(?(OR|Or)\)?\s+(?=[(\w])', '', t); t = re.sub(rf'^\(?{re.escape(x["part"])}\)+\s*', '', t) if x['part'] and not demand else t; m = re.match(r'^\(?([A-Da-d])\)?(?=[\s.):]|$)', t); n = K.num(st['marks']) or 0
                if om and m and not s.slip and len(t) < 5 and om.get(m[1].upper()): t = f'({m[1].upper()}) {om[m[1].upper()]}'
                a = ST.plain(ST.also(st['alt_accepted'])) if st['alt_accepted'].strip() else ''; out.append(f'{lab}{t}{f" **[{half(n)}]**" if n else ""}{f" *({a})*" if a else ""}'); lab = ''
        return out

XI = collections.Counter()                                  # marks of a question's parts that are Class XI content, not in the 2026-27 syllabus
def blocks():
    g = collections.OrderedDict()
    for r in V.I:
        if r['vi_alt'] != 'y' and r['chapter'] == 'X11': XI[(r['paper_id'], r['q_no'])] += sum(K.num(x['marks']) or 0 for x in V.steps[r['instance_id']])
        if r['vi_alt'] != 'y' and r['chapter'] != 'X11': g.setdefault((r['paper_id'], r['q_no']), []).append(r)
    return [Block(rs, K.BY.get(f'{p}-Q{int(n):02d}')) for (p, n), rs in g.items()]
BL = blocks(); ORDER = lambda b: (b.exam == 'SQP', -int(b.year), b.exam == 'COMPT', int(b.no))
SYL = collections.defaultdict(list)
for t, r in V.syl.items():
    if r['status'] == 'IN' and r['chapter'] in K.UNITS: SYL[r['chapter']].append(t)
def name(t): return K.FP_name(t) if t in FC else one(V.syl[t]['topic'])

def part_marks(b):
    """marks per topic: a case's parts go to their own topics"""
    return b.q.top if b.q else collections.Counter({t: b.marks * n / len(b.rows) for t, n in b.topics.items()})

def build(u):
    B = [b for b in BL if b.unit == u or any(K.TT.get(t, ('',))[0] == u or t in SYL[u] for t in part_marks(b))]; rn = K.ROMAN[u]; uname = K.UNITS[u]; used = []; kept = [b for b in B if not b.free]
    idea = sorted(set(SYL[u]) | {t for t in FC if FC[t]['chapter'] == u}, key=lambda t: (t[0] == 'U', t)); carr = collections.Counter(); ask = collections.defaultdict(list)
    for b in B:
        for t, m in part_marks(b).items():
            if t in idea: ask[t].append((b, m)); carr[t] += m if b.exam != 'SQP' else 0
    board = lambda t: [(b, m) for b, m in ask[t] if b.exam != 'SQP']; yrs = lambda t: sorted({b.year for b, _ in board(t)}); papers = lambda t: {b.pid for b, _ in board(t)}
    lev = lambda t: FC[t]['level'] if t in FC else 'LOW'; exp = lambda t: float(FC[t]['marks_expected']) if t in FC else 0.
    def how(t):
        c = collections.Counter('case part' if b.case else 'MCQ' if b.marks == 1 and b.type != 'AR' else 'assertion-reason' if b.type == 'AR' else mk(b.marks) for b, _ in board(t)); return ', '.join(f'{k} × {n}' for k, n in sorted(c.items(), key=lambda x: -x[1])) or 'new sample paper only'
    evid = lambda t: f"{exp(t):.1f} marks expected, chance {FC[t]['chance_on_one_paper']} (main papers: {FC[t]['years_asked']} of 4 years)" if t in FC else 'not asked in 2023 to 2026'
    wt = {y: [sum(m for b in BL if b.pid == p for t, m in part_marks(b).items() if t in idea) for p in sorted({b.pid for b in BL if b.year == y and b.exam != 'SQP'})] for y in YEARS}; P = []; w = P.append
    w(f'# Physical Education (048) · Unit {rn} · {uname} · Chapter Pack\n')
    w(f"*Built by the Mining Instructor on {TODAY}; every number computed by `instructor/tools/build_pe_units.py` from the PE vault with its corrections. Based on 4 full board years (2023 to 2026: one main and one compartment paper each), the 2022 Term 2 papers (half the syllabus) and the 2026-27 sample paper. Question text and scheme lines are the board's words; the mine's notes are left out.*\n")
    w('## Priorities\n'); w('*Every idea of the unit, the most marks first. This is where to start, not what to leave out. PE has one main paper a year, so HIGH, MEDIUM and LOW are rough: they come from the 2027 forecast (every year counts the same, compartment papers 0.35, sample paper 0.1).*\n')
    w('| Idea | Marks carried 2022 to 2026 | How often, which years | How it is asked | 2027 · evidence |'); w('|---|---|---|---|---|')
    for t in sorted(idea, key=lambda t: (-carr[t], t)): w(f"| {name(t)} | {half(round(carr[t], 2))} | {len(board(t))} questions in {len(yrs(t))} of 5 years ({', '.join(yrs(t)) or 'none'}) | {how(t)} | **{lev(t)}** · {evid(t)} |")
    w(''); w('## The unit at a glance\n')
    src = next((r['source'] for r in V.syl.values() if r['chapter'] == u), ''); m = re.search(r"weightage printed '([^']+)'", src); gm = next((r['group_marks'] for r in V.syl.values() if r['chapter'] == u), '')
    w(f"- **Weight.** Syllabus: {gm or 'not printed'} of the 80 printed marks{f' ({m[1]})' if m and 'b*' in m[1] else ''}. On the papers (main · compartment, printed marks): " + '; '.join(f"{y} {' · '.join(half(round(x, 2)) for x in wt[y])}" for y in YEARS) + '.')
    ty = collections.Counter(WORDS.get(x['q_type'], x['q_type']) for b in B if b.exam != 'SQP' for x in b.rows if (x['topic_id'] or f'U-{u}') in idea or x['chapter'] == u); w('- **Most-asked types** (question parts): ' + ', '.join(f'{k} {n}' for k, n in ty.most_common(7)) + '.')
    sqp = [b for b in B if b.exam == 'SQP']; w('- **New sample paper 2026-27:** ' + (', '.join(f'Q{b.no} ({mk(b.marks)})' for b in sorted(sqp, key=lambda b: int(b.no))) or 'nothing from this unit') + '.')
    no = [t for t in idea if not board(t)]; w('- **Not asked in the mined years (2022 to 2026):** ' + ('; '.join(name(t) for t in no) or 'every idea of the unit has been asked') + '. Not asked so far does not mean it won\'t come.')
    w(f"- **Kept for her papers and mocks:** {len(kept)} of the {len(B)} questions that touch this unit. They are counted in every number here and never quoted, so she meets them unseen. Don't ask the instructor for them.")
    w('- **NCERT lines:** the NCERT and the syllabus book are not in a repository, so no line or page is quoted from them (points 9 and 10 of each idea say what the board papers themselves show).\n')
    for i, t in enumerate(idea, 1):
        L = sorted(ask[t], key=lambda x: ORDER(x[0])); bd = board(t); fr = [b for b, _ in L if b.free and b.topic == t]; w(f'## {i} · {name(t)}\n')
        if not L: w(f'Not asked in the mined years (2022 to 2026) nor in the sample paper. **2027 watch: LOW** · no evidence yet.\n'); continue
        w(f"1. **Weight:** {len(bd)} questions, {half(round(carr[t], 2))} marks, in {len(yrs(t))} of 5 mined years ({', '.join(yrs(t)) or 'none'}), {len(papers(t))} of 10 board papers; sizes: {how(t)}{'; also in the sample paper' if any(b.exam == 'SQP' for b, _ in L) else ''}.")
        cv = collections.Counter(one(re.split(';', x['command_verb'])[0]) for b, _ in L if b.free for x in b.rows if x['command_verb'] and (x['topic_id'] or f'U-{u}') == t and x['q_type'] not in ('MCQ', 'AR') and len(x['command_verb']) < 40); w('2. **The board\'s words:** ' + (', '.join(f'"{k}"' + (f' ({n})' if n > 1 else '') for k, n in cv.most_common(8)) or 'only MCQ wording in the free questions') + '.')
        wr = [b for b in fr if b.marks > 1 and not b.slip]; vp = []
        for b in sorted(wr, key=lambda b: (b.exam == 'SQP', -b.marks, ORDER(b)))[1:5]: vp.append(f"    - {b.src} [{b.marks}]: " + ' · '.join(x if len(x) < 230 else x[:230].rsplit(' ', 1)[0] + ' …' for x in b.scheme()[:6]))
        w('3. **Value points** (scheme lines with their marks; the model question below has its own):'); P.extend(vp or ['    - see the model question.'] if any(b.marks > 1 for b in fr) else ['    - no written question on it is free; the MCQs below show the facts asked.'])
        w('4. **Twists**, one real example each, smallest first:'); seen = set()
        for b in sorted(fr, key=lambda b: (b.marks, ORDER(b))):
            k = (b.marks, WORDS.get(b.type, b.type)) if not b.case else (4, 'case')
            if k in seen: continue
            seen.add(k); used.append(b.uid); tx = ' / '.join(b.text()) if not b.case else ' / '.join(x for x in b.text()[:2]) + ' / …'; f = b.figs(); w(f"    - **{k[1]}, {mk(b.marks)}** · {b.src}: {tx if len(tx) < 420 else tx[:420].rsplit(' ', 1)[0] + ' …'}" + (f' *(figure in the paper: {f[0][:110].rsplit(" ", 1)[0]} …)*' if f and not b.case else ''))
        if not fr: w('    - every question on it is kept for her papers.')
        sl = [b for b in fr if b.slip]; cost = collections.Counter(tuple(half(K.num(s['marks'])) for x in b.rows for s in V.steps[x['instance_id']] if K.num(s['marks'])) for b in wr)
        w('5. **Traps:** ' + ('; '.join(re.sub(r"\s*\(?miners' Q-\d+\)?|[*⚠]|Found by this audit.*?\)\. |Queued in the vault as Q-\d+\. |official ", '', b.slip).strip() + f' ({b.src})' for b in sl) + '. ' if sl else '') + (f"The schemes split a written answer point by point ({'; '.join(' + '.join(k) for k, _ in cost.most_common(3))}), so a point left out is a mark or half a mark gone." if cost else 'MCQ and case parts are all or nothing.'))
        mq = sorted(wr, key=lambda b: (-(b.marks >= 3), b.exam == 'SQP', -b.marks, ORDER(b)))
        if mq:
            b = mq[0]; used.append(b.uid); w(f"6. **Model question** · {b.src} [{b.marks}]: {' / '.join(b.text())}"); [w(f'    - {x}') for x in b.scheme()]
        elif fr: b = fr[0]; used.append(b.uid); w(f"6. **Model question** · {b.src} [{b.marks}]: {' / '.join(b.text())}"); [w(f'    - {x}') for x in b.scheme()]
        else: w('6. **Model question:** none free.')
        w(f'7. **2027 watch: {lev(t)}** · {evid(t)}. A probability, never a promise.')
        cs = [ST.context(V.cases[x['case_id']]['context']) for b in fr if b.case for x in b.rows[:1] if x['case_id'] in V.cases]; w('8. **Case passages so far:** ' + (' · '.join(one(c).split('. ')[0] for c in cs[:3]) if cs else 'none in the free questions') + '.')
        tw = []; pool = [b for b in fr if b.q and not b.case]
        for a in pool:
            for b in pool:
                if a.uid < b.uid and a.year != b.year and K.PART[K.POS[a.uid]][K.POS[b.uid]] >= .42: tw.append((a, b))
        w('9. **Twins** (nearly the same question in two years): ' + (' · '.join(f"{a.src} “{a.text()[0][:90]}” and {b.src} “{b.text()[0][:90]}”" for a, b in tw[:3]) if tw else 'none among the free questions') + '.')
        w('10. **Every free question on it:** in the Bank (' + str(len(fr)) + ').\n')
    w('## For the whole unit\n'); mc = [b for b in B if b.marks == 1 and b.free and b.exam != 'SQP' or b.marks == 1 and b.free]; ar = [b for b in B if b.type == 'AR' and b.exam != 'SQP']
    w('**Lock list** (definitions the schemes print; learn them in these words):')
    n0 = len(P)
    for t in sorted(idea, key=lambda t: -exp(t)):
        d = next(((b, one(ST.strip(s['step_text']))) for b, _ in sorted(ask[t], key=lambda x: ORDER(x[0])) if b.free and b.topic == t for x in b.rows for s in V.steps[x['instance_id']] if s['step_kind'] == 'definition' and len(s['step_text']) > 40), None)
        if d: w(f'- {name(t).split(":")[0].split("(")[0].strip()}: {d[1][:330]} *({d[0].src})*')
    if len(P) == n0: w('- no definition stands in a free scheme; take them from the textbook.')
    neg = [b for b in mc if re.search(r'\bnot\b|except|incorrect', b.rows[0]['stem'], re.I)]; w(f"\n**MCQ and assertion-reason:** {sum(b.marks == 1 and b.type != 'AR' and b.exam != 'SQP' for b in B)} MCQs and {len(ar)} assertion-reason question{'' if len(ar) == 1 else 's'} in the board papers of 2023 to 2026." + (f" {len(neg)} of the {len(mc)} free ones turn{'s' if len(neg) == 1 else ''} the question round (NOT, except): underline that word first." if neg else ''))
    akey = collections.Counter()
    for b in ar + [b for b in B if b.type == 'AR' and b.exam == 'SQP']:
        if b.free and V.steps[b.rows[0]['instance_id']]:
            t = K.options(b.rows[0]).get(re.sub(r'[^A-D]', '', ST.strip(V.steps[b.rows[0]['instance_id']][0]['step_text']).upper()[:4])[:1], '').lower(); akey['the reason false' if re.search(r'reason \(r\) is false|\br\)? is false', t) else 'the assertion false' if re.search(r'assertion \(a\) is false|\ba\)? is false', t) else 'both true, but no explanation' if ' not ' in t else 'both true and the reason explains it' if t else ''] += 1
    akey.pop('', 0)
    if akey: w('Answers of the free assertion-reason questions: ' + ', '.join(f'{k} {n}' for k, n in akey.most_common()) + '. Check each statement alone, then ask "because?". The order of the four options changes from paper to paper, so read them every time.')
    w('\n**Question sizes and time:** 1 mark one line or a letter; 2 marks 60 to 90 words; 3 marks 100 to 150 words; case 4 × 1; 5 marks 200 to 300 words.')
    # the Bank
    Q = [f'# Physical Education (048) · Unit {rn} · {uname} · Chapter Bank\n', f"*Every free board question of the unit (2022 Term 2 to 2026, main and compartment, and the sample paper 2026-27) with its scheme lines word for word; built {TODAY} by `instructor/tools/build_pe_units.py`. {len(kept)} more questions that touch the unit are kept for her papers and mocks and stand nowhere here. Pictures are described; practise those with the paper open.*\n"]
    for t in idea:
        fr = [b for b in B if b.free and b.topic == t]; Q.append(f'## {name(t)} ({len(fr)})\n')
        if not fr: Q.append('No free question.\n')
        for b in sorted(fr, key=lambda b: (b.marks, ORDER(b))):
            used.append(b.uid); Q.append(f"**{b.src} · {mk(b.marks)} · {'case' if b.case else WORDS.get(b.type, b.type)}**\n"); Q += [x + '  ' for x in b.text()]
            if b.case and b.rows[0]['case_id'] in V.cases: Q.append(f"*Passage or picture in short (read it in the paper): {one(ST.context(V.cases[b.rows[0]['case_id']]['context']))}*")
            elif b.figs(): Q.append('*Figure: ' + ' '.join(one(f) for f in b.figs()[:2]) + '*')
            Q.append(''); Q += [f'- {x}' for x in b.scheme()]
            if XI[(b.pid, b.no)]: Q.append(f"- *The other {mk(XI[(b.pid, b.no)])} of this question pay for Class XI content, which is not in the 2026-27 syllabus.*")
            if b.slip: Q.append('- *Note: ' + re.sub(r'^Note:\s*', '', re.sub(r"\s*\(?miners' Q-\d+\)?|[*⚠]|Found by this audit.*?\)\. |Queued in the vault as Q-\d+\. |official ", '', b.slip).strip()) + '*')
            Q.append('')
    return f'PE Unit {u} {uname}'.replace(' (Children With Special Needs - Divyang)', ''), '\n'.join(P) + '\n', '\n'.join(Q) + '\n', list(dict.fromkeys(used)), B

def gate(pk, bk, used, B):
    f = []; txt = pk + bk
    if any(x in SU for x in used): f.append('a kept question is quoted')
    lab = {q.src for q in SECRET}
    if any(re.search(re.escape(l) + r'(?!\d)', txt) for l in lab): f.append('the label of a kept question stands in the text')
    if 'never asked' in txt.lower(): f.append('never asked')
    if re.search(r'printed (?:in|as|p\d)|\bp\d+\b|captioned|kind accuracy', txt): f.append('note left: ' + re.search(r'.{0,40}(?:printed (?:in|as|p\d)|\bp\d+\b|captioned|kind accuracy).{0,40}', txt)[0])
    if len(pk.encode()) > 34 * 1024: f.append(f'Pack {len(pk.encode()) / 1024:.0f} KB')
    return f

if __name__ == '__main__':
    LED = os.path.join(K.ROOT, 'instructor/ledgers/incoming/pe-english-pack_used.csv'); old = [r for r in list(csv.reader(open(LED)))[1:] if not r[1].startswith('PE Unit')] if os.path.exists(LED) else []; new = []
    for u in sys.argv[1:] or sorted(K.UNITS):
        n, pk, bk, used, B = build(u); f = gate(pk, bk, used, B); print('PASS' if not f else 'FAIL', n, f'Pack {len(pk.encode()) / 1024:.1f} KB, Bank {len(bk.encode()) / 1024:.1f} KB, {len(used)} quoted of {len(B)}', f)
        open(os.path.join(K.ROOT, 'packs', n + ' Chapter Pack.md'), 'w').write(pk); open(os.path.join(K.ROOT, 'packs', n + ' Chapter Bank.md'), 'w').write(bk); new += [[TODAY, f'PE Unit {u}', r['instance_id']] for b in B if b.uid in used for r in b.rows]
    if len(sys.argv) == 1:
        with open(LED, 'w', newline='') as h: w = csv.writer(h); w.writerow(['date', 'pack', 'uid']); w.writerows(old + new)
