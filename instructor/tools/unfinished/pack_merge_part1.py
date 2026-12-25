"""Chapter Pack and Chapter Bank (INSTRUCTOR.md §6.1, MI-07). Every number is computed here.

  python3 instructor/tools/pack.py PHY 01            -> writes the idea map, the Pack, the Bank,
                                                        pack_used.csv rows, and runs the Pack gate
Idea map: Physics from the mining registry (VERIFIED pattern codes, grouped by family under the
NCERT section of each code's topic); Maths and Chemistry (no pattern phase yet) from the syllabus
topic of each row and the keyword rules in instructor/packs/<SUB>-CH<nn>-rules.csv.
A rules file (all three subjects) has topic_id, keywords, idea. "uid:<regex>" places single questions (by the first copy's uid) and goes
first; "code:<regex>[ <keyword regex>]" places a pattern code; anything else is a keyword regex for its topic, first match wins, "." is
the topic's default. "idea:<name>" rows in ncert_sections.csv give an idea its own section and the NCERT order inside it. A "see:<chapter>" row there
prints one pointer line under its section, for a section whose questions are filed under another chapter.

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
Size (MI-07 §4): at most CAP KB. Who comes first when room is short: the ideas that are HIGH for 2027, then by the marks carried. All ideas keep
their full entry and as many as fit get the full treatment; then the last ones shrink to short entries (points 1, 3, 4, 8). A chapter that can't hold
4 model answers and 12 full entries in CAP may go up to MOST. Room left over goes to the scheme lines of further model questions, in the same order.
Secret questions: a question of the reserve (whole papers) or of instructor/ledgers/held-2027.csv (subject,uid,why) is counted in every weight and
frequency and never shown (MI-00 D11, D17): not its words, its kind, its key nor a note about it. Kept back with it are its copies and every question
of the chapter that prints the same question without being linked in the vault. The Bank lists the reserved ones by uid; held ones and the unlinked
repeats are never named, in the Pack, in the Bank or in this tool's output.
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
CAP, MOST, FLOOR = 34, 40, (4, 12)   # KB without the front page; the exception; the model answers and full entries the exception is for
LOCK_TYPES = {'DEF', 'DRV', 'DGM', 'GRF', 'NRX', 'RXN', 'STR', 'PRF'}   # the numericals' relations stand apart
PICK = ('MCQ', 'AR')                 # the scheme prints an option letter, not an answer


def short(t, n=150):
    t = ' '.join((t or '').split())
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' ...'


NOTE_RE = re.compile(r'\((?:[^()]|\([^()]*\))*\)')
NOTE_WORDS = re.compile(r'\b(printed|drawn|pasted|legible|sic|this row|the paper|crop|image|no equation|names? not)\b'
                        r'|\binferred split|\bof its own\b|\bis written\b|\bthis row\b|\b(above|below) (the arrow|it)\b|\bp\d+\b'
                        r'|^box\b|\bin the scheme\b|\bthe scheme (?:prints|writes)\b|^figures?: |\barrows?\b|^cell \d|^(?:the \d )?beside\b|^read as\b|^see the first\b', re.I)


def mark_notes(t):
    """The vault's scheme lines carry the miner's reading notes in brackets ("(printed 1/2 + 1/2 in one cell)", "(drawn: ...)",
    "(sic)"). They are not the board's words, so they print as *[note: ...]*; the board's own brackets, such as "(Any Three)",
    stay as printed (vault audit 15 Dec 2026, LESSONS L-33)."""
    def sub(m):
        inner = m.group(0)[1:-1].strip()
        return f"*[note: {inner}]*" if NOTE_WORDS.search(inner) else m.group(0)
    return NOTE_RE.sub(sub, t)

def segments(t):
    """the parts of a registry note or skeleton between its semicolons, brackets left whole"""
    return re.split(r';\s+(?![^()]*\))', ' '.join((t or '').split()))


def only_key(t):
    """does a skeleton say no more than "the right option"? ("key (1)", "1 mark for the correct option (...)", "test A alone; test R alone; ...")"""
    return not re.search(r'\w', re.sub(r"\b(?:INFERRED|key|only|printed|its|marks?|marked|not|no|working|is|are|the|an?|for|from|of|and|gives?|scheme|correct|right|option|answer"
                                      r"|1|test|r|alone|if|both|true|decide|whether|explains|judge|assertion|reason|separately|then|link)\b", ' ', NOTE_RE.sub(' ', t), flags=re.I))


def relation(t):
    """the first relation a numerical's skeleton marks: "relation R = R0 A^(1/3) (1/2); ratio ..." -> "R = R0 A^(1/3)" """
    for s in segments(t):
        s = re.sub(r'\s+\([\d/.]+(?:[ ,][^()]*)?\)$', '', s)
        if re.search(r'\S = \S', s):
            return re.sub(r'^(?:the )?(?:relation|formula) ', '', s)
    return ''


def whole(notes, n):
    """as many whole notes as fit in n characters, in their order; the first is never cut"""
    out = []
    for t in notes:
        if not out or len(' · '.join(out + [t])) <= n:
            out.append(t)
    return out


def as_printed(t):
    """a command word as the board prints it; only the first word's capital goes, so that "Define" and "define" count as one (KMnO4, Zn, M' keep theirs)"""
    return t[:1].lower() + t[1:] if t[1:2].islower() else t


ASKING = re.compile(r'\b(?:find|solve|the|following|of|given|that|by|when|where|is|are|for|an?|and|if|then|show|prove|obtain|write|in|to|with|hence|using|its|which|at|or|it|also|determine|verify)\b')


def gist(r):
    """what a question asks, to know a repeat the vault doesn't link: the words and signs of its stem without part letter and asking words, and of its
    options, each in no order (another paper shuffles them)"""
    signs = lambda t: ' '.join(sorted(re.findall(r'[a-z]+|\d+(?:\.\d+)?|[^\sa-z0-9(),.;:?\'"]', t)))
    stem = re.sub(r'^\s*(?:or\b\s*:?\s*)?(?:\((?:[a-h]|[ivx]+)\)\s*)*', '', r['stem'].lower())
    return signs(ASKING.sub(' ', stem)), signs(re.sub(r'(?:^|\|)\s*\(?[a-d]\)', ' ', (r['options'] or '').lower()))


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
        secs = [r for r in read_csv(os.path.join(ROOT, 'instructor/packs/ncert_sections.csv')) if r['subject'] == sub and r['chapter'] == ch]
        self.secmap = {r['topic_id']: (r['section_no'], r['section_name']) for r in secs}
        # the ideas of a section stand in NCERT order where ncert_sections.csv lists them ("idea:<name>" rows, in the file's order)
        self.order = {r['topic_id'][5:]: i for i, r in enumerate(secs) if r['topic_id'].startswith('idea:')}
        # "see:<chapter>" rows: (section, its name, the pointer line)
        self.see = [(r['section_no'], r['section_name'].split(':')[0], f"§{r['section_no']} {r['section_name'].rstrip('.')}"
                     + ('' if 'Chapter' in r['section_name'] else f": its questions are filed under Chapter {int(r['topic_id'][4:])}, see that Pack") + '.')
                    for r in secs if r['topic_id'].startswith('see:')]
        # a part whose lead-in the vault keeps only in `givens` (<subject>-pack-notes.csv, kind "lead": uid, own text or empty)
        self.lead = {r['key']: r['text'] or v.by[r['key']]['givens'] for r in read_csv(os.path.join(ROOT, f'instructor/packs/{sub}-pack-notes.csv')) if r['kind'] == 'lead' and r['key'] in v.by}
        res = reserved_uids(sub)
        self.rfam = {v.family(v.by[u]) for u in res if u in v.by}
        rows = [r for r in v.I if r['chapter'] == ch and r.get('vi_alt') != 'y']
        self.rows = rows
        self.fams = sorted({v.family(r) for r in rows})
        self.rules = read_csv(os.path.join(ROOT, f'instructor/packs/{sub}-CH{ch}-rules.csv'))
        # questions held for her prediction papers: never quoted, never named (HELD); a reserved one stays on the reserve's own path (listed by uid with all the others)
        self.hfam = {v.family(v.by[r['uid']]) for r in read_csv(HELD) if r['subject'] in (sub, NAMES[sub]) and r['uid'] in v.by} - self.rfam
        self.hfam |= self.repeats(self.rfam | self.hfam)
        self.kept = {c['instance_id'] for f in self.hfam for c in v.copies[f]}
        self.secret = {c['instance_id'] for f in self.rfam | self.hfam for c in v.copies[f]} | res   # every row no line may show or tell about

    def repeats(self, kept):
        """the chapter's other questions that print the same question as a kept one: the vault doesn't link every repeat, and a free copy would show a
        mock's question early. The same: the same words (a long text may hold the other), the same words in another order, or, under the same question
        number of the same year (the paper for visually impaired candidates), all but one word."""
        v, near = self.v, collections.defaultdict(list)
        bare = lambda r: re.sub(r'[^a-z0-9]+', '', (r['stem'] + r['options']).lower())
        copies = [c for f in kept for c in v.copies[f]]
        texts, asks = {bare(c) for c in copies}, collections.defaultdict(set)
        long = [w for w in texts if len(w) > 60]
        for c in copies:
            s, o = gist(c)
            asks[s].add(o)
            near[c['year'], c['exam'], c['q_no']].append(collections.Counter(f'{s} {o}'.split()))

        def same(r):
            x, (s, o) = bare(r), gist(r)
            if len(x) > 25 and x in texts or len(x) > 60 and any(x in w or w in x for w in long):
                return True
            if len(s) >= 20 and s in asks and (not o or len(s) > 40 or asks[s] & {o, ''}):
                return True
            mine = collections.Counter(f'{s} {o}'.split())
            return sum(mine.values()) >= 12 and any(sum(((mine - w) + (w - mine)).values()) <= 2 for w in near[r['year'], r['exam'], r['q_no']])
        return {v.family(r) for r in self.rows if v.family(r) not in kept and same(r)}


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

    def ideas(self):
        """({(section no, section name, family, idea): its questions}, its keys in teaching order)"""
        if getattr(self, '_ideas', None) is None:
            by = collections.OrderedDict()
            for f in self.fams:
                (sno, sname), iname, ikey = self.idea_of(f)
                by.setdefault((sno, sname, ikey, iname), []).append(f)
            # one idea per family, placed in the NCERT section that holds most of its questions
            merged = collections.OrderedDict()
            for k, fs in by.items():
                merged.setdefault(k[2], []).append((k, fs))
            ideas = collections.OrderedDict()
            for ikey, parts in merged.items():
                main = max(parts, key=lambda x: (len(x[1]), [-n for n in sec_key(x[0][0])] if x[0][0] != '?' else [0]))[0]
                ideas[(main[0], main[1], ikey, main[3])] = [f for _, fs in parts for f in fs]
            keys = sorted(ideas, key=lambda k: (place(k[0]), self.order.get(k[3], 10**6), -len(ideas[k])))
            # an idea whose every question is on a deleted topic (Ch 3: the potentiometer) is counted in the header, never listed (L-41)
            self._ideas = ideas, [k for k in keys if any(not self.v.deleted(self.v.by[f]) for f in ideas[k])]
        return self._ideas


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


