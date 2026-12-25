"""Chapter Pack and Chapter Bank (INSTRUCTOR.md §6.1, MI-07). Every number is computed here.

  python3 instructor/tools/pack.py PHY 01            -> writes the idea map, the Pack, the Bank,
                                                        pack_used.csv rows, and runs the Pack gate
Idea map: Physics from the mining registry (VERIFIED pattern codes, grouped by family under the
NCERT section of each code's topic); Maths and Chemistry (no pattern phase yet) from the syllabus
topic of each row and the keyword rules in instructor/packs/<SUB>-CH<nn>-rules.csv.
A rules file (all three subjects) has topic_id, keywords, idea. "uid:<regex>" places single questions (by the first copy's uid) and goes
first; "code:<regex>[ <keyword regex>]" places a pattern code; anything else is a keyword regex for its topic, first match wins, "." is
the topic's default. "idea:<name>" rows in ncert_sections.csv give an idea its own section and the NCERT order inside it.

The front page "Priorities" (her order of 25 Dec 2026, MI-00 D18): every idea of the chapter in one table, sorted by the marks it has
carried in the board years. The 2027 level of an idea comes from the tested forecast (instructor/predictions/2027/<subject>-topics.csv
and -kinds-in-topic.csv, MI-00 D17), and the idea's own "2027 watch" point prints the same level. The rule (Chapter.levels):
  1. an idea has the level of the topic that carries most of its marks;
  2. inside a topic its ideas are ranked by the marks their own kinds (pattern codes) are expected to bring in 2027; the ideas that hold
     the first 60% (the forecast's own cut for HIGH) keep the topic's level, the others stand one level lower;
  3. an idea asked only once, or in one year only, is never HIGH;
  4. an idea whose kinds bring under 0.1 marks a paper, or that no board year has asked, is LOW.
A subject or topic outside the forecast keeps the older watch rule (years asked).
The front page doesn't count towards the 30 KB of MI-07 §4: it repeats numbers that stand below, and no idea may lose its full entry
to it. The size loop and the gate measure the Pack without it and print both sizes.
Held questions (instructor/ledgers/held-2027.csv: subject,uid,why) are treated like reserved ones, with every copy and every question
of the chapter that has the same words without being linked in the vault; they are counted
with them and never named, in the Pack, in the Bank or in this tool's output (MI-00 D17, SECRET).
A chapter built again replaces its own rows in pack_used.csv. A lane of a parallel build (MI_LANE) writes that file locally in the
same way; the lane tool moves the rows.
"""
import sys, os, re, csv, collections, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import Vault, label, fmt, read_csv, write_csv, ROOT, LEDGERS, NAMES, kind, reserved_uids, is_vi

TODAY = datetime.date.today().isoformat()
TYPE = {'MCQ': 'MCQ', 'AR': 'assertion-reason', 'NUM': 'numerical', 'DRV': 'derivation / show that', 'DEF': 'define or state',
        'CON': 'explain or give reason', 'DGM': 'draw a diagram', 'GRF': 'graph', 'PRD': 'predict a change', 'CMP': 'compare',
        'APP': 'application', 'PRF': 'proof', 'CNV': 'conversion', 'RXN': 'reaction / product', 'STR': 'structure',
        'DST': 'distinguishing test', 'ORD': 'arrange in order', 'NRX': 'named reaction', 'EVL': 'evaluate', 'SLV': 'solve',
        'CASE': 'case-based', 'EXP': 'experiment or observation', 'DEV': 'device (principle, working)', 'MEC': 'mechanism'}
BRIEF = {'AR': 'A-R', 'DRV': 'derive or show', 'DEF': 'define or state', 'CON': 'explain', 'DGM': 'draw', 'PRD': 'predict', 'APP': 'apply', 'PRF': 'prove',
         'CNV': 'convert', 'RXN': 'reaction', 'DST': 'distinguish', 'ORD': 'put in order', 'CASE': 'case', 'EXP': 'experiment', 'DEV': 'device'}   # the front page's short names
RICH = {'PHY': 5, 'MAT': 6, 'CHE': 6}
LOCK_TYPES = {'DEF', 'DRV', 'DGM', 'GRF', 'NRX', 'RXN', 'STR', 'PRF'}


def short(t, n=150):
    t = ' '.join((t or '').split())
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' ...'


NOTE_RE = re.compile(r'\((?:[^()]|\([^()]*\))*\)')
NOTE_WORDS = re.compile(r'\b(printed|drawn|pasted|legible|sic|this row|the paper|crop|image|no equation|names? not)\b'
                        r'|\binferred split|\bof its own\b|\bis written\b|\bthis row\b|\b(above|below) (the arrow|it)\b|\bp\d+\b', re.I)


def mark_notes(t):
    """The vault's scheme lines carry the miner's reading notes in brackets ("(printed 1/2 + 1/2 in one cell)", "(drawn: ...)",
    "(sic)"). They are not the board's words, so they print as *[note: ...]*; the board's own brackets, such as "(Any Three)",
    stay as printed (vault audit 15 Dec 2026, LESSONS L-33)."""
    def sub(m):
        inner = m.group(0)[1:-1].strip()
        return f"*[note: {inner}]*" if NOTE_WORDS.search(inner) else m.group(0)
    return NOTE_RE.sub(sub, t)


def span(ys):
    """2023, 2024, 2025 -> 2023–2025"""
    out, ys = [], sorted(map(int, ys))
    for y in ys:
        if out and y == out[-1][1] + 1:
            out[-1][1] = y
        else:
            out.append([y, y])
    return ', '.join(str(a) if a == b else f'{a}, {b}' if b == a + 1 else f'{a}–{b}' for a, b in out)


FRONT = re.compile(r'\n## Priorities\n.*?(?=\n## )', re.S)


def body_kb(path):
    """the Pack's size in KB without its front page (the size rule at the top of this file)"""
    return len(FRONT.sub('', open(path, encoding='utf-8').read()).encode()) / 1024


def sec_key(s):
    return [int(x) if x.isdigit() else x for x in re.split(r'[.]', s)]


class Chapter:
    def __init__(self, sub, ch):
        self.sub, self.ch = sub, ch
        v = self.v = Vault(sub)
        self.name = next((t['chapter_name'] for t in v.syl.values() if t['chapter'] == ch), '')
        self.secmap = {r['topic_id']: (r['section_no'], r['section_name'])
                       for r in read_csv(os.path.join(ROOT, 'instructor/packs/ncert_sections.csv'))
                       if r['subject'] == sub and r['chapter'] == ch}
        # the ideas of a section stand in NCERT order where ncert_sections.csv lists them ("idea:<name>" rows, in the file's order)
        self.order = {r['topic_id'][5:]: i for i, r in enumerate(read_csv(os.path.join(ROOT, 'instructor/packs/ncert_sections.csv')))
                      if r['subject'] == sub and r['chapter'] == ch and r['topic_id'].startswith('idea:')}
        res = reserved_uids(sub)
        self.rfam = {v.family(v.by[u]) for u in res if u in v.by}
        rows = [r for r in v.I if r['chapter'] == ch and r.get('vi_alt') != 'y']
        self.rows = rows
        self.fams = sorted({v.family(r) for r in rows})
        self.rules = read_csv(os.path.join(ROOT, f'instructor/packs/{sub}-CH{ch}-rules.csv'))
        # questions held for her prediction papers: never quoted, never named (HELD)
        self.hfam = {v.family(v.by[r['uid']]) for r in read_csv(HELD) if r['subject'] in (sub, NAMES[sub]) and r['uid'] in v.by} if os.path.exists(HELD) else set()
        # the vault doesn't link every repeat: a question of this chapter with a held question's words is held too
        bare = lambda r: re.sub(r'[^a-z0-9]+', '', (r['stem'] + r['options']).lower())
        words = {bare(c) for f in self.hfam for c in v.copies[f]}
        same = lambda x: len(x) > 25 and (x in words or len(x) > 60 and any(len(w) > 60 and (x in w or w in x) for w in words))
        self.hfam |= {v.family(r) for r in rows if words and same(bare(r))}
        self.hfam -= self.rfam                      # a reserved one stays on the reserve's own path (listed by uid with all the others)
        self.kept = {c['instance_id'] for f in self.hfam for c in v.copies[f]}

    # -------------------------------------------------- families
    def copies(self, f):
        return [c for c in self.v.copies[f] if c.get('vi_alt') != 'y']

    def regular(self, f):
        return [c for c in self.copies(f) if kind(c) in ('MAIN', 'COMPT')]

    def board(self, f):        # copies in a board paper a candidate sat (regular or VI)
        return [c for c in self.copies(f) if kind(c) in ('MAIN', 'COMPT', 'VI')]

    def reserved(self, f):
        return f in self.rfam or f in self.hfam

    def show(self, f):
        """the row to quote for a family: a regular set first (MI-07 §4), newest first"""
        cs = sorted(self.copies(f), key=lambda c: ({'MAIN': 0, 'COMPT': 1, 'SQP': 2, 'VI': 3}.get(kind(c), 4), -int(c['year']), c['paper_code']))
        return cs[0]

    def sec_of(self, idea, default):
        """an idea may name its own NCERT section in ncert_sections.csv (topic_id "idea:<name>"), when a syllabus topic
        covers several sections (Chemistry Ch 10: L-41)"""
        return self.secmap.get('idea:' + idea, default)

    def idea_of(self, f):
        v, r = self.v, self.v.by[f]
        for ru in self.rules:                                     # "uid:<regex>" places a single question, before any other rule
            if ru['keywords'].startswith('uid:') and re.fullmatch(ru['keywords'][4:], f):
                return self.sec_of(ru['idea'], self.secmap.get(r['topic_id'], ('?', 'other'))), ru['idea'], ru['idea']
        if self.sub == 'PHY':
            c = v.code_of(r)
            if c:
                g = v.reg[c]
                sec = self.secmap.get(g['topic_id'], ('?', '?'))
                # a rules file may split a family that spans two NCERT ideas (Ch 3: Kirchhoff and Wheatstone; L-41)
                for ru in self.rules:
                    cre, _, kre = ru['keywords'][5:].partition(' ')   # "code:<regex>[ <keyword regex>]", as in Maths and Chemistry
                    if ru['keywords'].startswith('code:') and re.fullmatch(cre, c) and (not kre or re.search(kre, r['stem'] + ' ' + r['options'], re.I)):
                        return self.sec_of(ru['idea'], sec), ru['idea'], ru['idea']
                sec = self.secmap.get(g['family'].split(' ', 1)[0], sec)
                return sec, g['family'].split(' ', 1)[1] if ' ' in g['family'] else g['family'], g['family']
        sec = self.secmap.get(r['topic_id'], ('?', 'other'))
        text = r['stem'] + ' ' + r['options']
        # code rules first ("code:<pattern code regex>[ <keyword regex>]", topic_id "*"): the miner's VERIFIED pattern code
        # places the question, a keyword only splits one code between two ideas (PROGRESS: move the Maths and Chemistry idea
        # maps to the registry; vault audit 15 Dec 2026, LESSONS L-34)
        c = v.code_of(r)
        for ru in self.rules:
            if not ru['keywords'].startswith('code:'):
                continue
            cre, _, kre = ru['keywords'][5:].partition(' ')
            if c and re.fullmatch(cre, c) and (not kre or re.search(kre, text, re.I)):
                return self.sec_of(ru['idea'], self.secmap.get(r['topic_id'], ('?', 'other'))), ru['idea'], ru['idea']
        hit = next((ru for ru in self.rules if ru['topic_id'] == r['topic_id'] and not ru['keywords'].startswith(('code:', 'uid:'))
                    and re.search(ru['keywords'], text, re.I)), None)
        if (hit is None or hit['keywords'] == '.') and 'drawn' in r['stem']:
            # the stem is a drawn scheme the vault cannot write out: read the scheme's own lines for its reaction
            # (only for a row the stem alone would put in a catch-all, so no row placed by its stem moves; 12 Dec 2026)
            st, _ = v.scheme(r)
            if not st:
                st, _ = v.scheme(v.by[f])
            stext = ' '.join(s['step_text'] for s in st)
            alt = next((ru for ru in self.rules if ru['topic_id'] == r['topic_id'] and ru['keywords'] != '.' and not ru['keywords'].startswith(('code:', 'uid:'))
                        and re.search(ru['keywords'], stext, re.I)), None)
            hit = alt or hit
        if hit and hit['keywords'] != '.':
            return self.sec_of(hit['idea'], sec), hit['idea'], hit['idea']
        # a catch-all row joins the idea that most rows of its own VERIFIED pattern code were placed in by the rules
        # (only rows of an "Other ..." catch-all move, LESSONS L-30; a '.' rule that names a real idea, as each
        # Maths topic's default does, is a deliberate home and keeps its rows; vault audit 15 Dec 2026, L-34)
        if c and self.sub != 'PHY' and (hit is None or hit['idea'].startswith('Other')):
            best = self.code_majority().get(c)
            if best:
                return sec, best, best
        if hit:
            return self.sec_of(hit['idea'], sec), hit['idea'], hit['idea']
        tn = v.syl.get(r['topic_id'], {}).get('topic', 'other')
        return sec, 'Other questions on ' + tn[0].lower() + tn[1:], 'other:' + r['topic_id']

    def code_majority(self):
        """pattern code -> the idea most of its rows get from a specific (non-catch-all) rule, if any"""
        if getattr(self, '_cm', None) is None:
            self._cm = {}
            cnt = collections.defaultdict(collections.Counter)
            for f in self.fams:
                r = self.v.by[f]
                c = self.v.code_of(r)
                if not c:
                    continue
                text = r['stem'] + ' ' + r['options']
                ru = next((ru for ru in self.rules if ru['topic_id'] == r['topic_id'] and not ru['keywords'].startswith(('code:', 'uid:'))
                           and re.search(ru['keywords'], text, re.I)), None)
                if ru and ru['keywords'] != '.':
                    cnt[c][ru['idea']] += 1
            self._cm = {c: k.most_common(1)[0][0] for c, k in cnt.items()}
        return self._cm

    # -------------------------------------------------- numbers
    def years_mined(self):
        return sorted({r['year'] for r in self.v.I if kind(r) in ('MAIN', 'COMPT')})

    def papers(self):
        return sorted({r['paper_id'] for r in self.v.I if kind(r) in ('MAIN', 'COMPT')})

    def weight(self):
        """chapter marks per regular main paper, by year: compulsory, and OR sides A and B apart"""
        v = self.v
        out = {}
        main = collections.defaultdict(lambda: [0.0, 0.0, 0.0])
        pids = {r['paper_id'] for r in v.I if kind(r) == 'MAIN'}
        yr = {r['paper_id']: r['year'] for r in v.I}
        # an 'any k of n' question counts at its printed marks, shared evenly over its parts (L-32, L-41)
        qs = collections.defaultdict(list)
        for r in v.I:
            if r['paper_id'] in pids and r.get('vi_alt') != 'y':
                qs[(r['paper_id'], r['q_no'], r['side'])].append(r)
        for (pid, _, side), rs in qs.items():
            tot = sum(v.marks(r) for r in rs)
            pm = max([float(r['q_marks_printed']) for r in rs if re.match(r'^[\d.]+$', r['q_marks_printed'] or '')] or [0])
            share = pm / tot if pm and tot > pm + 1e-9 and v.any_k(rs) else 1.0
            k = 0 if not side else (1 if side == 'A' else 2)
            main[pid][k] += share * sum(v.marks(r) for r in rs if r['chapter'] == self.ch)
        for pid in pids:
            y = yr[pid]
            out.setdefault(y, []).append(main[pid] if pid in main else [0.0, 0.0, 0.0])
        return {y: (len(l), sum(x[0] for x in l) / len(l), sum(x[1] for x in l) / len(l), sum(x[2] for x in l) / len(l))
                for y, l in sorted(out.items())}


    # -------------------------------------------------- the 2027 level (the rule stands at the top of this file)
    def worth(self, f):
        """the marks a question carries, counted once"""
        return self.v.marks(self.v.by[f]) or self.v.marks(self.show(f)) or 0

    def asked(self, fs):
        return [f for f in fs if self.regular(f) and not self.v.deleted(self.v.by[f])]

    def levels(self, ideas):
        """{idea key: (level, evidence for the table, short evidence for the watch point)} from the tested forecast; an idea the
        forecast can't place is left out and keeps the older watch rule"""
        name = os.path.join(ROOT, 'instructor/predictions/2027', {'PHY': 'physics', 'MAT': 'maths', 'CHE': 'chemistry'}.get(self.sub, '-'))
        if not os.path.exists(name + '-topics.csv'):
            return {}
        v, topics = self.v, {r['topic_id']: r for r in read_csv(name + '-topics.csv')}
        kinds = {(r['topic_id'], r['pattern_code']): float(r['marks_expected']) for r in read_csv(name + '-kinds-in-topic.csv')}   # kinds.py: every kind under each topic it is asked in
        years, pair = self.years_mined(), lambda f: (v.by[f]['topic_id'], v.code_of(v.by[f]))
        total = collections.Counter()
        for f in self.asked(self.fams):
            total[pair(f)] += self.worth(f)
        main, own = {}, {}
        for k, fs in ideas.items():
            carried, share = collections.Counter(), collections.Counter()
            for f in self.asked(fs):
                carried[v.by[f]['topic_id']] += self.worth(f)
                share[pair(f)] += self.worth(f)
            for f in fs if not carried else []:                       # asked in sample or VI papers only: its topic, no marks
                carried[v.by[f]['topic_id']] += 1
            best = [t for t, _ in sorted(carried.items(), key=lambda x: (-x[1], x[0])) if t in topics]
            if best:
                main[k] = best[0]
                own[k] = sum(kinds.get(p, 0) * m / total[p] for p, m in share.items() if total[p])   # a kind two ideas share is split by marks
        out, order = {}, ['HIGH', 'MEDIUM', 'LOW']
        for t in set(main.values()):
            ks = sorted((k for k in main if main[k] == t), key=lambda k: (-own[k], k))
            whole, before, top = sum(own[k] for k in ks), 0.0, topics[t]
            for k in ks:
                ys = {c['year'] for f in self.asked(ideas[k]) for c in self.regular(f)}
                i = order.index(top['level'])
                low = whole and before >= 0.6 * whole - 1e-9
                before += own[k]
                if low or i == 0 and (len(ys) <= 1 or len(self.asked(ideas[k])) <= 1):
                    i = min(i + 1, 2)
                if own[k] < 0.1 or not ys:
                    i = 2
                lv = order[i]
                rec = f"in {len(ys)} of {len(years)} years" if ys else 'not yet in a board year'
                mine = f"{own[k]:.1f}" if own[k] >= 0.1 else 'under 0.1'
                fc = f"topic {top['rank']} of {len(topics)}"
                e = float(top['marks_expected'])
                num = f"{f'{e:.1f}' if e >= .05 else 'under 0.1'} marks expected, on {top['chance_on_one_paper']} of papers"
                head = f"{fc}: {num}" if lv == top['level'] else f"{fc} is {top['level']} ({num})"
                less = lv != top['level']
                out[k] = (lv, f"{head}{', this idea only' if less and own[k] >= 0.1 else ', this idea' if less else '; this idea'} {mine}, {rec}",
                          f"topic {top['rank']}{' is ' + top['level'] if less else ''}, this idea {mine} marks, {rec}")
        return out


HELD = os.path.join(LEDGERS, 'held-2027.csv')
_CH = {}


def build(sub, ch, nrich=None, nfull=None):
    C = _CH.setdefault((sub, ch), None) or Chapter(sub, ch)   # the vault is read once, not once per size attempt
    _CH[(sub, ch)] = C
    v = C.v
    subj = NAMES[sub]
    years = C.years_mined()
    npapers = len(C.papers())
    ideas = collections.OrderedDict()
    for f in C.fams:
        (sno, sname), iname, ikey = C.idea_of(f)
        ideas.setdefault((sno, sname, ikey, iname), []).append(f)
    # one idea per family, placed in the NCERT section that holds most of its questions
    merged = collections.OrderedDict()
    for k, fs in ideas.items():
        merged.setdefault(k[2], []).append((k, fs))
    ideas = collections.OrderedDict()
    for ikey, parts in merged.items():
        main = max(parts, key=lambda x: (len(x[1]), [-n for n in sec_key(x[0][0])] if x[0][0] != '?' else [0]))[0]
        ideas[(main[0], main[1], ikey, main[3])] = [f for _, fs in parts for f in fs]
    keys = sorted(ideas, key=lambda k: (sec_key(k[0]) if k[0] != '?' else [99], C.order.get(k[3], 10**6), -len(ideas[k])))
    used = set()
    deleted = [f for f in C.fams if v.deleted(v.by[f])]
    # an idea whose every question is on a deleted topic (Ch 3: the potentiometer) is counted in the header, never listed (L-41)
    keys = [k for k in keys if any(not v.deleted(v.by[f]) for f in ideas[k])]

    # ---------- the idea map
    imap = []
    for n, k in enumerate(keys, 1):
        fs = ideas[k]
        imap.append({'idea_no': n, 'section_no': k[0], 'section_name': k[1], 'idea': k[3], 'family': k[2],
                     'topic_ids': ' '.join(sorted({v.by[f]['topic_id'] for f in fs})),
                     'codes': ' '.join(sorted({v.code_of(v.by[f]) for f in fs} - {''})), 'questions': len(fs)})
    write_csv(os.path.join(ROOT, f'instructor/packs/{sub}-CH{ch}-ideas.csv'),
              ['idea_no', 'section_no', 'section_name', 'idea', 'family', 'topic_ids', 'codes', 'questions'], imap)

    # ---------- helpers
    def stats(fs):
        reg = [f for f in fs if C.regular(f) and not v.deleted(v.by[f])]
        vio = [f for f in fs if not C.regular(f) and any(kind(c) == 'VI' for c in C.copies(f)) and not v.deleted(v.by[f])]
        ys = sorted({c['year'] for f in reg for c in C.regular(f)})
        ps = {c['paper_id'] for f in reg for c in C.regular(f)}
        mk = sum(v.marks(v.by[f]) if v.marks(v.by[f]) else v.marks(C.show(f)) for f in reg)
        sqp = [f for f in fs if all(kind(c) == 'SQP' for c in C.copies(f))]
        return reg, vio, ys, ps, mk, sqp

    def base(reg, ys, ps, mk, once=False):   # once: say how questions are counted (the header says it for every idea)
        if not reg:
            return f"not asked in the mined board years ({', '.join(years)})"
        return (f"asked {len(reg)} time{'s' * (len(reg) != 1)} in {len(ys)} of {len(years)} mined years "
                f"({', '.join(ys)}), in {len(ps)} of {npapers} papers, {fmt(mk)} mark{'s' * (mk != 1)} in all" + (' (each question counted once)' if once else ''))

    def usable(f):
        return not C.reserved(f) and not v.deleted(v.by[f])

    def quote(f, full=True, n=170):
        r = C.show(f)
        used.add(r['instance_id'])
        fig = ' *(figure in the paper: ask the instructor)*' if r['has_figure'] == 'y' else ''
        txt = r['stem'] if full else short(r['stem'], n)
        if r['options'] and full:
            txt += ' — ' + r['options']
        return f"{label(r)} [{fmt(v.marks(r) or v.marks(v.by[f]))}]: {txt}{fig}"

    def scheme_lines(f):
        r = C.show(f)
        st, src = v.scheme(r)
        if not st:
            st, src = v.scheme(v.by[f])
        out = [f"    - {mark_notes(' '.join(s['step_text'].split()))} **[{s['marks']}]**" for s in st]
        if src == 'origin':
            out.insert(0, '    - *(scheme lines of the same question in another set of the series)*')
        return out, bool(st)

    def watch(reg, ys):
        recent = [y for y in ys if y >= str(max(int(y) for y in years) - 1)] if years else []
        if len(ys) >= 3 and recent:
            return 'high', f"asked in {len(ys)} of {len(years)} years, including {', '.join(recent)}"
        if len(ys) >= 2 or (recent and len(reg) >= 2):
            return 'medium', f"asked in {len(ys)} of {len(years)} years, {len(reg)} questions"   # the years are in point 1
        if reg:
            return 'low', f"asked {len(reg)} time{'s' * (len(reg) != 1)}, only in {', '.join(ys)}"
        return 'low', 'not asked in the mined board years'

    LV = C.levels(ideas)

    def level(k):
        """(level, evidence for the front page, evidence for the watch point): one source for both, so they never disagree"""
        if k in LV:
            return LV[k]
        reg, _, ys, _, _, _ = stats(ideas[k])
        w, why = watch(reg, ys)
        return w.upper(), why, why

    # ---------- header numbers
    W = C.weight()
    allreg, allvio, allys, allps, allmk, _ = stats(C.fams)
    tc = collections.Counter()
    tm = collections.defaultdict(collections.Counter)
    for f in allreg:
        r = C.show(f)
        tc[r['q_type']] += 1
        mm = v.marks(r) or v.marks(v.by[f])
        tm[r['q_type']][fmt(mm) if mm else '?'] += 1
    rank = sorted(keys, key=lambda k: -len(stats(ideas[k])[0]))
    syl = [t for t in v.syl.values() if t['chapter'] == ch]
    unasked = [t for t in syl if t['status'] == 'IN' and not any(v.by[f]['topic_id'] == t['topic_id'] for f in allreg)]
    named = reserved_uids(sub)   # read once: reading the ledger per row made a Pack take minutes (L-41)
    ruids = named | C.kept
    resv = sorted({c['instance_id'] for f in C.fams if C.reserved(f) for c in C.copies(f) if c['instance_id'] in named})
    nresv = sum(1 for f in C.fams if C.reserved(f))
    mresv = len({c['instance_id'] for f in C.fams if C.reserved(f) for c in C.copies(f) if c['instance_id'] in ruids})
    resq = collections.defaultdict(set)
    for u in resv:
        r = v.by[u]
        resq[f"{r['year']} {r['paper_code']}"].add(f"Q{r['q_no']}")

    L = []
    L.append(f"# {subj} · Chapter {int(ch)} {C.name} · Chapter Pack\n")
    # ---------- the front page: Priorities
    def ways(fs):
        """how it is asked: how often each type came, with the marks it usually has"""
        by = collections.defaultdict(collections.Counter)
        for f in fs:
            by[v.by[f]['q_type']][C.worth(f)] += 1
        ts = sorted(by.items(), key=lambda x: (-sum(x[1].values()), x[0]))
        out = []
        for ty, c in ts[:3]:
            m = max(c, key=lambda x: (c[x], x))
            out.append(f"{sum(c.values())} {BRIEF.get(ty, TYPE.get(ty, ty))}" + (f" ({fmt(m)} m)" if m else ''))
        rest = sum(sum(c.values()) for _, c in ts[3:])
        return ', '.join(out) + (f', {rest} in other forms' if rest else '')

    table = []
    for k in keys:
        reg, vio, ys, ps, mk, sqp = stats(ideas[k])
        lv, why, _ = level(k)
        other = '; '.join([f'VI papers {len(vio)}×'] * bool(vio) + [f'sample papers {len(sqp)}×'] * bool(sqp))
        table.append((-mk, -len(reg), len(table), k, [f"{k[3]} (§{k[0]})", fmt(mk), f"{len(reg)}× in {len(ps)} paper{'s' * (len(ps) != 1)}" if reg else (other or 'not yet'),
                                                       span(ys) or 'none', ways(reg or vio or sqp) or 'not yet', f'**{lv}**', why]))
    table.sort(key=lambda x: x[:3])
    L.append("## Priorities\n")
    L.append(f"*Every idea of the chapter, the most marks first. A question is counted once, however many sets printed it; the base is {len(years)} mined board years ({span(years)}) "
             f"and {npapers} board papers, main and compartment. \"4 MCQ (1 m)\" means asked four times as an MCQ, usually for 1 mark.*\n")
    L.append("*2027: an idea has the level of its topic in the tested forecast (\"What to learn first\"). Inside a topic the ideas that hold the first 60% of its expected marks keep that level and the "
             "others stand one lower; asked once or in one year only is never HIGH; under 0.1 expected marks a paper is LOW." + (" An idea outside the forecast is judged by the years it was asked in." if any(k not in LV for k in keys) else '') + "*\n" if LV else
             "*2027: HIGH = asked in three years or more and lately, MEDIUM = in two years, or twice lately, LOW = the rest.*\n")
    L.append("| # | Idea | Marks | Asked | Years | How it is asked | 2027 | Evidence |\n|---|---|---|---|---|---|---|---|")
    for n, (_, _, _, k, cells) in enumerate(table, 1):
        L.append(f"| {n} | " + ' | '.join(x.replace('|', '\\|') for x in cells) + ' |')
    L.append("\n## How this Pack was built\n")
    L.append(f"*Built by the Mining Instructor on {TODAY}; every number computed by `instructor/tools/pack.py` from the "
             f"{subj} vault. Based on {len(years)} mined board year{'s' * (len(years) != 1)} ({', '.join(years)}), "
             f"{npapers} board papers (main and compartment sets), plus the sample papers. Question text and scheme lines are the vault's, "
             f"word for word; the vault writes maths in one line (x^2, sqrt(3), vec(E), 3e7 = 3 × 10^7). Text in *[note: …]* inside a scheme line is "
             f"the miner's reading note (what the scheme drew, how its marks were printed), not the board's words. Point 9 (NCERT star lines) "
             f"comes when the NCERT PDF is in a repository; ideas with fewer than 4 forms list them all, others list 3 here and the rest in the Bank.*\n")
    L.append("**How to read the counts.** A question is counted once however many sets printed it; a visually-impaired "
             "paper's own questions are counted apart; deleted-syllabus questions are left out of the teaching items.\n")
    L.append("## The chapter at a glance\n")
    L.append("**Weight** (average marks per main paper; OR = marks on the two sides of an internal choice, of which she answers one):\n")
    L.append("| Year | Papers | Compulsory | OR side A | OR side B |\n|---|---|---|---|---|")
    for y, (n, a, b, c) in W.items():
        L.append(f"| {y} | {n} | {a:.1f} | {b:.1f} | {c:.1f} |")
    if sub == 'PHY' and any(a + b + c == 0 for n, a, b, c in W.values()):
        L.append("\n*A year with 0.0 throughout did not examine this chapter: the 2022 board papers were Term 2, half the syllabus.*")
    L.append(f"\n**In all:** {base(allreg, allys, allps, allmk, once=True)}." + (f" Visually-impaired papers only: {len(allvio)} more." if allvio else ''))
    L.append("\n**Most-asked question types:** " + ', '.join(f"{TYPE.get(t, t)} {n}" for t, n in tc.most_common(6)) + '.')
    L.append("\n**Most-asked ideas:** " + '; '.join(f"{k[3]} ({len(stats(ideas[k])[0])})" for k in rank[:6]) + '.')
    L.append("\n**Not asked in the mined years:** " + ('; '.join(f"{t['topic']} ({t['topic_id']})" for t in unasked) or 'every syllabus topic of the chapter has been asked') + '.')
    if deleted:
        L.append(f"\n**Deleted-syllabus questions** (counted apart, never taught): {len(deleted)}.")
    L.append("\n**NCERT star lines and case-passage sources:** the NCERT PDF is not in a repository yet, so points 9 and 10 below list only what the board papers themselves show (MI-00 D12).")
    L.append("\n**Value points:** point 3 gives each idea's value-point skeletons from the mining registry (the pattern phase's VERIFIED codes: what the schemes mark, mark by mark); point 7 prints a model question's scheme lines word for word for the most-asked ideas; the Bank holds every scheme line.")
    if resv:
        L.append(f"\n**Reserved for mocks: don't use:** {nresv} questions of this chapter (printed {mresv} times across the sets) in " + ', '.join(sorted({k.rsplit('/', 1)[0] for k in resq})) + " (every set of those series)" + (", and any single question held back for her papers" if os.path.exists(HELD) else '') + "; the Bank lists the reserved ones by uid.\n")
    else:
        L.append("\n**Reserved for mocks:** " + ("no series of this chapter; single questions held back for her papers are left out.\n" if os.path.exists(HELD) else
                 "none of this chapter's mined questions; the reserve years for this subject are not mined yet.\n"))

    # ---------- per section, per idea
    cursec = None
    rich = {k for k in rank[:(RICH.get(sub, 8) if nrich is None else nrich)]}
    for n, k in enumerate(keys, 1):
        fs = ideas[k]
        reg, vio, ys, ps, mk, sqp = stats(fs)
        if k[0] != cursec:
            cursec = k[0]
            L.append(f"\n## §{k[0]} {k[1]}\n")
        L.append(f"### {n}. {k[3]}\n")
        if nfull is not None and k not in rank[:nfull]:
            # short entry: one of the chapter's least-asked ideas; its questions and scheme lines are in the Bank
            L.append(f"*Short entry (one of the chapter's least-asked ideas); every question on it, with scheme lines, is in the Bank.*")
            L.append(f"1. **Weight:** {base(reg, ys, ps, mk)}" + (f"; sample papers: {len(sqp)}" if sqp else '') + '.')
            tw = collections.defaultdict(list)
            for f in reg + sqp:
                tw[v.by[f]['q_type']].append(f)
            parts = []
            for t, l in sorted(tw.items(), key=lambda x: -len(x[1])):
                ex = [f for f in l if usable(f)]
                ex.sort(key=lambda f: (v.marks(C.show(f)) or 9, -int(C.show(f)['year'])))
                parts.append(f"{TYPE.get(t, t)} ({len(l)})" + (f", e.g. {used.add(C.show(ex[0])['instance_id']) or label(C.show(ex[0]))}" if ex else ', all reserved'))
            L.append("2. **Forms asked:** " + '; '.join(parts) + '.')
            w, _, why = level(k)
            L.append(f"3. **2027 watch:** {w} ({why}).")
            L.append('')
            continue
        L.append(f"1. **Weight:** {base(reg, ys, ps, mk)}" + (f"; VI papers only: {len(vio)}" if vio else '') + (f"; sample papers: {len(sqp)}" if sqp else '') + '.')
        verbs = collections.Counter(short(v.by[f]['command_verb'], 60).lower() for f in reg + sqp
                                    if v.by[f]['command_verb'] and not v.by[f]['command_verb'].startswith('Select the correct'))
        L.append(f"2. **The board's words:** " + (', '.join(f'"{w}" ({c})' for w, c in verbs.most_common(4 if k in rich else 2)) if verbs else 'MCQ only ("select the correct answer")') + '.')
        codes = collections.Counter(v.code_of(v.by[f]) for f in fs if v.code_of(v.by[f]))
        codes = collections.Counter({c: n for c, n in codes.items() if v.reg[c].get('skeleton')})
        if codes:
            L.append("3. **Value points** (what the scheme marks, from the mining registry's skeletons):")
            for c, _ in codes.most_common(2 if k in rich else 1):
                L.append(f"    - {v.reg[c]['name']}: {short(v.reg[c]['skeleton'], 200 if k in rich else 110)}")
        else:
            L.append("3. **Value points:** no pattern code on this idea yet: " + ("the model question's scheme lines (point 7)." if k in rich else "in the Bank, with the model question."))
        tw = collections.defaultdict(list)
        for f in reg + sqp:
            tw[v.by[f]['q_type']].append(f)
        L.append("4. **Twists** (each form, simplest first, one real example):")
        forms = sorted(tw.items(), key=lambda x: min(v.marks(C.show(f)) or 9 for f in x[1]))
        more = forms[3:] if k not in rich and len(forms) > 4 else []
        for t, l in forms[:len(forms) - len(more)]:
            ex = [f for f in l if usable(f)]
            ex.sort(key=lambda f: (v.marks(C.show(f)) or 9, -int(C.show(f)['year'])))
            L.append(f"    - {TYPE.get(t, t)} ({len(l)}): " + ((quote(ex[0], full=False, n=70) if k in rich else (used.add(C.show(ex[0])['instance_id']) or label(C.show(ex[0])))) if ex else 'all reserved for mocks'))
        if more:
            L.append(f"    - {len(more)} more forms in the Bank: " + ', '.join(f"{TYPE.get(t, t)} ({len(l)})" for t, l in more))
        traps = [t for t in (clean_trap(v, v.reg[c].get('traps'), set(fs), ruids) for c in codes) if t]
        L.append("5. **Traps:** " + (short(' · '.join(dict.fromkeys(traps)), 220 if k in rich else 120) if traps else 'none in the schemes yet') + '.')
        missing = [y for y in years if y not in ys]
        L.append("6. **Not asked in:** " + (', '.join(missing) if missing else 'asked in every mined year') + '.')
        cand = [f for f in reg if usable(f) and C.show(f)['has_figure'] != 'y' and v.scheme(C.show(f))[1] == 'own']
        cand += [f for f in reg if usable(f) and C.show(f)['has_figure'] != 'y' and f not in cand and v.scheme(C.show(f))[1] != 'none']
        # a written answer shows how marks are won; an option letter does not: MCQ and A-R only when nothing else is usable (L-41)
        cand.sort(key=lambda f: (C.show(f)['q_type'] in ('MCQ', 'AR'), C.show(f)['stem'].lstrip().startswith('...'), -int(C.show(f)['year']), -(v.marks(C.show(f)) or 0)))
        if cand and k in rich:
            L.append("7. **Model question:** " + quote(cand[0]))
            sl, _ = scheme_lines(cand[0])
            L.extend(sl)
        elif cand:
            L.append("7. **Model question:** " + quote(cand[0], full=False, n=120) + ' (scheme lines in the Bank)')
        else:
            L.append("7. **Model question:** none usable yet (every board question on it is reserved, figure-bound or has no scheme).")
        w, _, why = level(k)
        L.append(f"8. **2027 watch:** {w} ({why}).")
        cf = [f for f in reg if v.by[f]['case_id']]   # a reserved passage is counted, never pointed at (L-43)
        cases, nres = sorted({label(C.show(f)) for f in cf if not C.reserved(f)}), sum(1 for f in cf if C.reserved(f))
        if cf:
            L.append('10. **Case passages on it:** ' + '; '.join(cases[:4] + ([f"{nres} part{'s' * (nres != 1)} reserved for mocks"] if nres else [])) + '.')
        twins = []
        for c, _ in codes.most_common(1):
            twins = [f for f in fs if v.code_of(v.by[f]) == c and usable(f) and C.regular(f)]
        if sub != 'PHY':
            twins = [f for f in cand]
        seen, tw2 = set(), []
        for f in sorted(twins, key=lambda f: -int(C.show(f)['year'])):
            if C.show(f)['paper_id'] not in seen:
                seen.add(C.show(f)['paper_id'])
                tw2.append(f)
        twins = tw2[:3 if k in rich else 2]
        if len(twins) >= 2:
            mq = cand[0] if cand else None   # the model question is already quoted under point 7: its label only
            L.append("11. **Twin lineup:** " + ' | '.join(f"{label(C.show(f))} (the model question)" if f == mq else
                                                          f"{label(C.show(f))}: {short(C.show(f)['givens'] or C.show(f)['stem'], 70 if k in rich else 55)}" for f in twins))
            used.update(C.show(f)['instance_id'] for f in twins)
        L.append('')

    # ---------- per piece practice, per chapter lists
    L.append("\n## Practice sets by section\n*Board twins per question type, unreserved, simplest first; NCERT exercises come when the NCERT PDF is in a repository.*\n")
    secs = collections.OrderedDict()
    for k in keys:
        secs.setdefault((k[0], k[1]), []).extend(ideas[k])
    for (sno, sname), fs in secs.items():
        byt = collections.defaultdict(list)
        for f in fs:
            if usable(f) and C.regular(f) and C.show(f)['has_figure'] != 'y':
                byt[C.show(f)['q_type']].append(f)
        items = []
        for t, l in sorted(byt.items()):
            l.sort(key=lambda f: (v.marks(C.show(f)) or 9, -int(C.show(f)['year'])))
            items.append(f"{TYPE.get(t, t)}: " + ', '.join(label(C.show(f)) for f in l[:1]))
            used.update(C.show(f)['instance_id'] for f in l[:1])
        L.append(f"- **§{sno}** " + ('; '.join(items) if items else 'no unreserved figure-free board question yet') + '.')
    L.append("\n## The lock list (ranked by how often the board asked it)\n")
    lock = collections.Counter()
    for f in allreg:
        r = C.show(f)
        if r['q_type'] in LOCK_TYPES:
            nm = v.reg[v.code_of(r)]['name'] if sub == 'PHY' and v.code_of(r) else C.idea_of(f)[1]
            lock[(nm, TYPE.get(r['q_type'], r['q_type']))] += 1
    for (nm, t), c in lock.most_common(15):
        L.append(f"- {nm} · {t} · {c}×")
    L.append("\n## MCQ and assertion-reason patterns\n")
    ar = collections.Counter()
    for f in allreg:
        r = C.show(f)
        if r['q_type'] == 'AR':
            st, _ = v.scheme(r)
            key = next((s['step_text'] for s in st if s['step_kind'] == 'key'), '')
            m = re.search(r'\(([A-D])\)', key)
            if m:
                ar[m.group(1)] += 1
    mcq = sum(1 for f in allreg if C.show(f)['q_type'] == 'MCQ')
    L.append(f"- MCQs asked: {mcq}; assertion-reason: {sum(ar.values()) or 0} with keys " + (', '.join(f'({k}) {n}' for k, n in sorted(ar.items())) or 'none recorded') + '.')
    mqf = {f for f in allreg if C.show(f)['q_type'] in ('MCQ', 'AR')}
    mt = [clean_trap(v, v.reg[c].get('traps'), mqf, ruids) for c in sorted({v.code_of(C.show(f)) for f in mqf} - {'', None})]
    for t in [t for t in dict.fromkeys(mt) if t][:6]:
        L.append(f"- {short(t, 200)}")
    L.append("\n## Derivations and their syllabus limits\n")
    nlim = len(L)
    for t in syl:
        if t['limitation'] or any(C.show(f)['q_type'] == 'DRV' and v.by[f]['topic_id'] == t['topic_id'] for f in allreg):
            nd = sum(1 for f in allreg if C.show(f)['q_type'] == 'DRV' and v.by[f]['topic_id'] == t['topic_id'])
            L.append(f"- {t['topic']}: {nd} derivation question{'s' * (nd != 1)}" + (f"; syllabus: {t['limitation']}" if t['limitation'] else '') + '.')
    if len(L) == nlim:
        L.append("- No derivation asked in the mined board years, and the syllabus sets no limit on this chapter's topics.")
    L.append("\n## Question types and their marks\n")
    L.append("| Type | Asked | By marks |\n|---|---|---|")
    for t, n in tc.most_common():
        L.append(f"| {TYPE.get(t, t)} | {n} | " + ', '.join((f"{m} m × {c}" if m != '?' else f"part marks not printed × {c}") for m, c in sorted(tm[t].items(), key=lambda x: float(x[0]) if x[0] != '?' else 99)) + ' |')
    pack = '\n'.join(L) + '\n'

    # ---------- the Bank
    B = [f"# {subj} · Chapter {int(ch)} {C.name} · Chapter Bank\n",
         f"*Every usable board question of the chapter, grouped by idea, with its scheme lines word for word ({TODAY}; based on {len(years)} mined years, {', '.join(years)}). "
         "Reserved questions are listed by uid only" + ("; single questions held back for her own papers are left out" if os.path.exists(HELD) else '') + ". Text in *[note: …]* inside a scheme line is the miner's reading note (what the scheme drew, "
         "how its marks were printed), not the board's words.*\n"]
    for n, k in enumerate(keys, 1):
        fs = ideas[k]
        B.append(f"\n## {n}. {k[3]} (§{k[0]})\n")
        for f in sorted(fs, key=lambda f: (-int(C.show(f)['year']), C.show(f)['paper_code'])):
            if v.deleted(v.by[f]):
                continue
            if f in C.hfam:                          # held for her papers: left out without a word
                continue
            if C.reserved(f):
                B.append(f"- {f}: reserved for mocks: don't use")
                continue
            B.append(f"- **{quote(f)}**" + (f" (also in {len(C.board(f)) - 1} other set{'s' * (len(C.board(f)) != 2)})" if len(C.board(f)) > 1 else ''))
            sl, has = scheme_lines(f)
            B.extend(sl if has else ['    - *(no scheme lines in the vault: answer key not yet available)*'])
    bank = '\n'.join(B) + '\n'

    pk = os.path.join(ROOT, 'packs', f'{subj} Ch {ch} Chapter Pack.md')
    bk = os.path.join(ROOT, 'packs', f'{subj} Ch {ch} Chapter Bank.md')
    os.makedirs(os.path.dirname(pk), exist_ok=True)
    open(pk, 'w').write(pack)
    open(bk, 'w').write(bank)
    pu = read_csv(os.path.join(LEDGERS, 'pack_used.csv'))
    mine = f'{subj} Ch {ch}'
    first = {}                                   # a uid quoted before keeps the date it was first quoted
    for r in pu:
        if r['pack'] == mine:
            first.setdefault(r['uid'], r['date'])
    at = next((i for i, r in enumerate(pu) if r['pack'] == mine), len(pu))
    before = sum(1 for r in pu[:at] if r['pack'] != mine)
    pu = [r for r in pu if r['pack'] != mine]
    pu[before:before] = [{'date': first.get(u, TODAY), 'pack': mine, 'uid': u} for u in sorted(used)]
    write_csv(os.path.join(LEDGERS, 'pack_used.csv'), ['date', 'pack', 'uid'], pu)
    return pk, bk, used, C


CITE = re.compile(r'(?:SQP (20\d\d)-(\d\d)|(20\d\d)(C?)(?: (main|compartment))?[ -](\d\d(?:[/(]?[A-Z0-9]+\)?)*)) Q(\d+)((?:\(\w+\))*)')


def cites(v, t):
    """The questions a registry note names ('2025 55/5/1 Q31(b)(i)', '2023-5553 Q2', 'SQP 2025-26 Q18'), as lists of the vault's rows."""
    out = []
    for m in CITE.finditer(t):
        q = m.group(7).lstrip('0')
        if m.group(1):
            rows = [r for r in v.I if r['exam'] == 'SQP' and r['year'] == '20' + m.group(2) and r['q_no'].lstrip('0') == q]
        else:
            code = re.sub(r'[^A-Z0-9]', '', m.group(6))
            ids = [f"{m.group(3)}C-{code}"] if m.group(4) or m.group(5) == 'compartment' else [f"{m.group(3)}-{code}", f"{m.group(3)}C-{code}"]
            rows = next((x for x in ([r for r in v.I if r['paper_id'] == i and r['q_no'].lstrip('0') == q] for i in ids) if x), [])
        out.append((m, rows))
    return out


def clean_trap(v, t, fams, res):
    """A registry note as one idea may print it (L-43). A note belongs to a code, and one code can feed two ideas, so a note about a
    question of another idea is dropped; a note that tells the answer or working of a reserved question is dropped, and a general
    rule that only cites one in brackets keeps the rule and loses the citation."""
    if not t or t.startswith('No trap printed'):
        return ''
    resd = lambda rows: any(r['instance_id'] in res for r in rows)
    mine = lambda rows: not rows or any(v.family(r) in fams for r in rows)
    drop = []

    def paren(m):
        cs = cites(v, m.group(0))
        if not cs:
            return m.group(0)
        good = [c for c, rows in cs if not resd(rows) and mine(rows)]
        if len(good) == len(cs):
            return m.group(0)
        about = m.string[m.end():].startswith(':') or '(sic)' in m.string[:m.start()]   # the note is about that one question, not a rule
        if not good and (about or not any(resd(rows) for _, rows in cs)):
            drop.append(1)
        return ' (' + '; '.join(c.group(0) for c in good) + ')' if good else ''
    t = re.sub(r'\s*\((?:[^()]|\([^()]*\))*\)', lambda m: paren(m) if CITE.match(m.group(0).strip()[1:]) else m.group(0), t)
    if drop:
        return ''
    keep = []
    for seg in re.split(r';\s+(?![^()]*\))', t):
        bare = re.sub(r'\s*\((?:[^()]|\([^()]*\))*\)', lambda m: '' if CITE.match(m.group(0).strip()[1:]) else m.group(0), seg)
        cs = cites(v, bare)
        if any(resd(rows) or not mine(rows) for _, rows in cs):
            head = bare[:cs[0][0].start()]
            if head.rstrip().endswith(':') and len(head.split()) >= 5:
                keep.append(head.rstrip()[:-1])
            continue
        keep.append(seg)
    return '; '.join(keep).strip()


def gate(sub, ch, pk, used, C):
    """MI-07 §2 step 7"""
    v = C.v
    txt = open(pk).read()
    bank = open(pk.replace('Chapter Pack', 'Chapter Bank')).read()
    out = []
    res = reserved_uids(sub)
    bad = [u for u in used if u not in v.by or v.family(v.by[u]) in C.rfam or u in res]
    out.append(('every quoted uid real and unreserved', not bad, ', '.join(bad[:5])))
    out.append(('no "never asked"', 'never asked' not in txt.lower(), ''))
    bad = [u for u in used if v.deleted(v.by[u])]
    out.append(('no deleted-syllabus item', not bad, ', '.join(bad[:5])))
    bad = [m.group(0) for l in txt.splitlines() if l.startswith(('5. **Traps', '- ')) for m, rows in cites(v, l) if any(r['instance_id'] in res for r in rows)]
    labs = {label(v.by[u]) for u in res if u in v.by}
    bad += [x for x in re.findall(r'(?:Board|Compartment) 20\d\d(?: \(Term 2\))? · [\w/]+ · Q[\w()-]+', txt) if x in labs]
    out.append(('no note tells about a reserved question, no line points at one', not bad, ', '.join(bad[:5])))
    figs = [u for u in used if v.by[u]['has_figure'] == 'y']
    bad = [u for u in figs if label(v.by[u]) in txt and f"{label(v.by[u])} [" in txt and 'ask the instructor' not in txt.split(label(v.by[u]) + ' [', 1)[1][:2500]]
    out.append(('figure questions say "ask the instructor"', not bad, ', '.join(bad[:5])))
    lines = [l for l in txt.splitlines() if re.match(r'1\. \*\*Weight', l)]
    out.append(('every count carries its base', all('of ' in l or 'not asked' in l for l in lines), ''))
    both = txt + bank                                    # held questions are counted here, never printed: she can read this output
    bad = [u for u in used if u in C.kept or u in v.by and v.family(v.by[u]) in C.hfam]
    bad += [x for x in C.kept | {label(v.by[u]) for u in C.kept} if x in both and re.search(r'(?<![\w-])' + re.escape(x) + r'(?![\w(-])', both)]
    bad += [l for l in txt.splitlines() if l.startswith(('5. **Traps', '- ')) for m, rows in cites(v, l) if any(r['instance_id'] in C.kept for r in rows)]
    out.append(('no held question quoted or named, in the Pack or the Bank', not bad, f'{len(bad)} places' if bad else ''))
    rows = [[c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', l)[1:-1]] for l in (FRONT.search(txt) or [''])[0].splitlines() if re.match(r'\| \d+ \|', l)]
    heads = dict(re.findall(r'^### \d+\. (.+)$\n(?:(?!^### ).*\n)*?\d\. \*\*2027 watch:\*\* (\w+)', txt, re.M))
    marks = [float(r[2]) for r in rows]
    out.append((f'Priorities: all {len(heads)} ideas, the most marks first, each with the level of its 2027 watch',
                len(rows) == len(heads) == len(re.findall(r'^### \d+\. ', txt, re.M)) and marks == sorted(marks, reverse=True)
                and all(heads.get(r[1].rsplit(' (§', 1)[0]) == r[6].strip('*') for r in rows), ''))
    kb = body_kb(pk)
    out.append((f'size {kb:.1f} KB without the Priorities page, {len(txt.encode()) / 1024:.1f} KB with it (about 30 KB; up to 34 KB only to keep the most-asked ideas\' value points, MI-07 §4)', kb <= 34, ''))
    for n, ok, m in out:
        print(('PASS ' if ok else 'FAIL ') + n + (': ' + m if m else ''))
    return all(ok for _, ok, _ in out), kb


if __name__ == '__main__':
    sub, ch = sys.argv[1], sys.argv[2]
    pul = os.path.join(LEDGERS, 'pack_used.csv')
    before = open(pul).read()
    # fewer full model questions until the Pack fits (MI-07: about 30 KB); never fewer than 2
    # Four full model answers on the most-asked ideas are worth more than full entries on the least-asked (LESSONS L-35):
    # at 4 model answers, shorten the least-asked ideas (never below 12 full entries, L-41) before dropping to 3 or 2.
    R = RICH.get(sub, 8)
    tries = ([(r, None) for r in range(R, 3, -1)] + ([(4, f) for f in range(30, 11, -1)] if R >= 4 else [])
             + [(3, None)] + [(3, f) for f in range(30, 12, -1)] + [(2, None)] + [(2, f) for f in range(30, 5, -1)])
    for nrich, nfull in tries:
        open(pul, 'w').write(before)
        pk, bk, used, C = build(sub, ch, nrich, nfull)
        if body_kb(pk) <= 34:   # MI-07 §4: keep the value points, trim repetition first, say the size (L-31)
            break
    print(f'full model questions: {nrich} ideas; full entries: {nfull or "all"}')
    gone = {(r['pack'], r['uid']) for r in csv.DictReader(before.splitlines())} - {(r['pack'], r['uid']) for r in read_csv(pul)}
    print(f'pack_used.csv: {len(used)} rows for this chapter' + (f'; {len(gone)} rows of its last version are no longer quoted and left the ledger' if gone else ''))
    ok, kb = gate(sub, ch, pk, used, C)
    print('PACK GATE', 'PASS' if ok else 'FAIL', pk, f'{kb:.1f} KB; Bank {os.path.getsize(bk) / 1024:.1f} KB; quoted {len(used)}')
