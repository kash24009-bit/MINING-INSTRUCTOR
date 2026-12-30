"""Chapter Pack and Chapter Bank (INSTRUCTOR.md §6.1, MI-07). Every number is computed here.

  python3 instructor/tools/pack.py PHY 01            -> writes the idea map, the Pack, the Bank,
                                                        pack_used.csv rows, and runs the Pack gate
Idea map: Physics from the mining registry (VERIFIED pattern codes, grouped by family under the
NCERT section of each code's topic); Maths and Chemistry (no pattern phase yet) from the syllabus
topic of each row and the keyword rules in instructor/packs/<SUB>-CH<nn>-rules.csv.
A rules file (all three subjects) has topic_id, keywords, idea. "uid:<regex>" places single questions (by the first copy's uid) and goes
first; "code:<regex>[ <keyword regex>]" places a pattern code; anything else is a keyword regex for its topic, first match wins, "." is
the topic's default. "idea:<name>" rows in ncert_sections.csv give an idea its own section and the NCERT order inside it. A "see:<chapter>" row there
prints one pointer line under its section, for a section whose questions are filed under another chapter. instructor/packs/<SUB>-pack-notes.csv
(kind "lead", key = uid) gives a part the lead-in that the paper prints above it.

The front page "Priorities" (her order of 25 Dec 2026, MI-00 D18): every idea of the chapter in one table, sorted by the marks it has
carried in the board years. The 2027 level of an idea comes from the tested forecast (instructor/predictions/2027/<subject>-topics.csv
and -kinds-in-topic.csv, MI-00 D17), and the idea's own "2027 watch" point prints the same level. The rule (Chapter.levels):
  1. an idea has the level of the topic that carries most of its marks;
  2. inside a topic its ideas are ranked by the marks their own kinds (pattern codes) are expected to bring in 2027; the ideas that hold
     the first 60% (the forecast's own cut for HIGH) keep the topic's level, the others stand one level lower;
  3. an idea asked only once, or in one year only, is never HIGH;
  4. an idea whose kinds bring under 0.1 marks a paper, or that no board year has asked, is LOW.
A subject or topic outside the forecast keeps the older watch rule (years asked).
Size (MI-07 §4): at most CAP KB without the front page, which repeats numbers that stand below; both sizes are printed. Who comes first when room is
short: the ideas that are HIGH for 2027, then by the marks carried. All ideas keep their full entry and as many as fit get the full treatment; then the
last ones shrink to short entries (points 1, 3, 4, 8). A chapter that can't hold 4 model answers and 12 full entries in CAP may go up to MOST. Room left
over goes to the scheme lines of further model questions, in the same order.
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

_label = label


def label(r):
    """the miner splits one printed question into (d1), (d2); the paper has no such parts"""
    return re.sub(r'\(d(\d)\)', r' (part \1)', _label(r))


TODAY = datetime.date.today().isoformat()
TYPE = {'MCQ': 'MCQ', 'AR': 'assertion-reason', 'NUM': 'numerical', 'DRV': 'derivation / show that', 'DEF': 'define or state',
        'CON': 'explain or give reason', 'DGM': 'draw a diagram', 'GRF': 'graph', 'PRD': 'predict a change', 'CMP': 'compare',
        'APP': 'application', 'PRF': 'proof', 'CNV': 'conversion', 'RXN': 'reaction / product', 'STR': 'structure',
        'DST': 'distinguishing test', 'ORD': 'arrange in order', 'NRX': 'named reaction', 'EVL': 'evaluate', 'SLV': 'solve',
        'CASE': 'case-based', 'EXP': 'experiment or observation', 'DEV': 'device (principle, working)', 'MEC': 'mechanism'}
BRIEF = {'AR': 'A-R', 'DRV': 'derive or show', 'DEF': 'define or state', 'CON': 'explain', 'DGM': 'draw', 'PRD': 'predict', 'APP': 'apply', 'PRF': 'prove',
         'CNV': 'convert', 'RXN': 'reaction', 'DST': 'distinguish', 'ORD': 'put in order', 'CASE': 'case', 'EXP': 'experiment', 'DEV': 'device'}   # the short names, for the front page and the ideas
RICH = {'PHY': 5, 'MAT': 6, 'CHE': 6}
CAP, MOST, FLOOR = 34, 40, (4, 12)   # KB without the front page; the exception; the model answers and full entries the exception is for
LOCK_TYPES = {'DEF', 'DRV', 'DGM', 'GRF', 'NRX', 'RXN', 'STR', 'PRF'}   # the numericals' relations stand apart
NAMED = 6                            # the other kinds of an idea named in one line, at most
PICK = ('MCQ', 'AR')                 # the scheme prints an option letter, not an answer


def short(t, n=150):
    t = ' '.join((t or '').split())
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' ...'


NOTE_RE = re.compile(r'\((?:[^()]|\([^()]*\))*\)')
NOTE_WORDS = re.compile(r'\b(printed|drawn|pasted|legible|sic|this row|the paper|crop|image|no equation|names? not)\b'
                        r'|\binferred split|\bof its own\b|\bis written\b|\bthis row\b|\b(above|below) (the arrow|it)\b|\bp\d+\b'
                        r'|^box\b|\bin the scheme\b|\bthe scheme (?:prints|writes)\b|^figures?: |\barrows?\b|^cell \d|^(?:the \d )?beside\b|^read as\b|^see the first\b|\bsign chart\b|^number line\b|\bbrace\b|\bnot a slip\b|\blabelled\b|\bscheme labels\b|\bis not mentioned\b|\bbeside\b', re.I)


def mark_notes(t):
    """The vault's scheme lines carry the miner's reading notes in brackets ("(printed 1/2 + 1/2 in one cell)", "(drawn: ...)",
    "(sic)"). They are not the board's words, so they print as *[note: ...]*; the board's own brackets, such as "(Any Three)",
    stay as printed (vault audit 15 Dec 2026, LESSONS L-33)."""
    def sub(m):
        inner = m.group(0)[1:-1].strip()
        return f"*[note: {inner}]*" if NOTE_WORDS.search(inner) else m.group(0)
    t = re.sub(r'\s*\([^()]*\b(?:T2-|SQP)?20?\d\d\w*-\w+-Q\w[\w-]*[^()]*\)', '', t)   # "(structure of 2023-6521-Q29B)": the miner's own pointer to another question, no board words
    t = NOTE_RE.sub(sub, t)
    return re.sub(r'\[((?:figure|graph|number line|sign chart|sign of|diagram|drawing|curve|sketch)\b[^\[\]]*)\]', r'*[note: \1]*', t)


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


def form(t):
    """the short name of a question type"""
    return BRIEF.get(t, TYPE.get(t, t))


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


def place(sno):
    """where a section stands in the chapter; "?" comes last"""
    return sec_key(sno) if sno != '?' else [99]


class Chapter:
    def __init__(self, sub, ch):
        self.sub, self.ch = sub, ch
        v = self.v = Vault(sub)
        self.name = next((t['chapter_name'] for t in v.syl.values() if t['chapter'] == ch), '')
        self.name = {'Applications of Derivatives': 'Application of Derivatives', 'Application of the Integrals': 'Application of Integrals',
                     'Three-dimensional Geometry': 'Three Dimensional Geometry'}.get(self.name, self.name)      # NCERT's own names
        self.warn = {r['key']: r['text'] for r in read_csv(os.path.join(ROOT, f'instructor/packs/{sub}-pack-notes.csv')) if r['kind'] == 'warn'}
        self.trap = {r['key']: r['text'] for r in read_csv(os.path.join(ROOT, f'instructor/packs/{sub}-pack-notes.csv')) if r['kind'] == 'trap'}
        secs = [r for r in read_csv(os.path.join(ROOT, 'instructor/packs/ncert_sections.csv')) if r['subject'] == sub and r['chapter'] == ch]
        self.secmap = {r['topic_id']: (r['section_no'], r['section_name']) for r in secs}
        # the ideas of a section stand in NCERT order where ncert_sections.csv lists them ("idea:<name>" rows, in the file's order)
        self.order = {r['topic_id'][5:]: i for i, r in enumerate(secs) if r['topic_id'].startswith('idea:')}
        # "see:<chapter>" rows: (section, its name, the pointer line)
        self.see = [(r['section_no'], r['section_name'].split(':')[0], f"§{r['section_no']} {r['section_name'].rstrip('.')}"
                     + ('' if 'Chapter' in r['section_name'] else f": its questions are filed under Chapter {int(r['topic_id'][4:])}, see that Pack") + '.')
                    for r in secs if r['topic_id'].startswith('see:')]
        # a part whose lead-in the vault keeps only in `givens` (<subject>-pack-notes.csv, kind "lead": uid, own text or empty)
        self.first = {r['key'] for r in read_csv(os.path.join(ROOT, f'instructor/packs/{sub}-pack-notes.csv')) if r['kind'] == 'model'}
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
        number of the same year (the paper for visually impaired candidates), all but one word, or, for an MCQ, the same long stem with most of its options."""
        v, near = self.v, collections.defaultdict(list)
        bare = lambda r: re.sub(r'[^a-z0-9]+', '', (r['stem'] + r['options']).lower())
        copies = [c for f in kept for c in v.copies[f]]
        texts, asks = {bare(c) for c in copies}, collections.defaultdict(set)
        long = [w for w in texts if len(w) > 60]
        halves = lambda r: (re.sub(r'[^a-z0-9]+', '', r['stem'].lower()), set(re.findall(r'\w+', r['options'].lower())))
        picks = [halves(c) for c in copies if c['options']]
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
            stem, opts = halves(r)
            if opts and any(min(len(stem), len(p)) > 40 and (p in stem or stem in p) and 2 * len(opts & q) >= len(opts | q) for p, q in picks):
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
            if c and re.fullmatch(cre, c) and (not kre or re.search(kre, text + (' ' + r['givens'] if '(?#givens)' in kre else ''), re.I)):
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
        """the board years whose papers could ask this chapter: the 2022 papers were Term 2, half the syllabus, and a chapter they left out
        isn't "missing" there (28 Dec 2026; the same rule as the miner's teacher editions)"""
        return sorted({r['year'] for r in self.v.I if kind(r) in ('MAIN', 'COMPT') and r['chapter'] == self.ch})

    def left_out(self):
        return sorted({r['year'] for r in self.v.I if kind(r) in ('MAIN', 'COMPT')} - set(self.years_mined()))

    def papers(self):
        ys = set(self.years_mined())
        return sorted({r['paper_id'] for r in self.v.I if kind(r) in ('MAIN', 'COMPT') and r['year'] in ys})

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
            main[pid][k] += share * sum(v.marks(r) for r in rs if r['chapter'] == self.ch and not v.deleted(r))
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
                          f"topic {top['rank']}{' is ' + top['level'] if less else ''}, this idea {mine} marks" + ('' if ys else ', ' + rec))   # the years are in point 1
        return out


HELD = os.path.join(LEDGERS, 'held-2027.csv')
_CH = {}


def chapter(sub, ch):
    """the vault is read once, not once per size attempt"""
    if (sub, ch) not in _CH:
        _CH[sub, ch] = Chapter(sub, ch)
    return _CH[sub, ch]


def build(sub, ch, nrich=None, nfull=None):
    """writes the idea map, the Pack and the Bank; nrich ideas get the full treatment (None: the subject's usual number), nfull a full entry (None: all)"""
    C = chapter(sub, ch)
    v = C.v
    subj = NAMES[sub]
    years = C.years_mined()
    npapers = len(C.papers())
    ideas, keys = C.ideas()
    used = set()
    deleted = [f for f in C.fams if v.deleted(v.by[f])]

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
                f"({span(ys)}), in {len(ps)} of {npapers} papers, {fmt(mk)} mark{'s' * (mk != 1)} in all" + (' (each question counted once)' if once else ''))

    def usable(f):
        return not C.reserved(f) and not v.deleted(v.by[f])

    def tag(f):
        """the label of a question the Pack points at, entered as used"""
        used.add(C.show(f)['instance_id'])
        return label(C.show(f))

    def quote(f, full=True, n=170):
        r = C.show(f)
        fig = ' *(figure in the paper: ask the instructor)*' if r['has_figure'] == 'y' else ''
        txt = r['stem'] if full else short(r['stem'], n)
        if r['options'] and full:
            txt += ' — ' + r['options']
        if full and r['instance_id'] in C.lead:
            txt += f" *[note: given above this part in the paper: {C.lead[r['instance_id']]}]*"
        m = v.marks(r) or v.marks(v.by[f])
        return f"{tag(f)} [{fmt(m) if m else 'part marks not printed'}]: {txt}{fig}"

    def scheme_lines(f):
        r = C.show(f)
        st, src = v.scheme(r)
        if not st:
            st, src = v.scheme(v.by[f])
        cells = []                               # a cell the scheme prints once with two marks stands in the vault as two equal lines
        for s in st:
            t = ' '.join(s['step_text'].split())
            if cells and cells[-1][0] == t:
                cells[-1][1].append(s['marks'])
            else:
                cells.append((t, [s['marks']]))
        out = [f"    - {mark_notes(t)} **[{' + '.join(m)}]**" for t, m in cells]
        if src == 'origin':
            out.insert(0, '    - *(scheme lines of the same question in another set of the series)*')
        return out, bool(st)

    def simplest(fs):
        """the usable ones among them, the smallest and newest first"""
        return sorted((f for f in fs if usable(f)), key=lambda f: (v.marks(C.show(f)) or 9, -int(C.show(f)['year'])))

    def models(fs):
        """an idea's usable board questions with a scheme and no figure, the best model first. A written answer shows how marks are won, an option letter
        doesn't (L-41); a stem that stands alone; never a part under 1 mark while a fuller question is usable; the marks that have carried most in the
        idea's written questions; the newest; its own printed scheme"""
        reg, carried = stats(fs)[0], collections.Counter()
        for f in reg:
            if v.by[f]['q_type'] not in PICK:
                carried[C.worth(f)] += C.worth(f)
        usual = max(carried, key=lambda m: (carried[m], m)) if carried else 0
        often = collections.Counter(v.code_of(v.by[f]) for f in fs)
        first = lambda f: C.show(f)['instance_id'] in C.first
        free = lambda fs: [f for f in fs if usable(f) and (first(f) or C.show(f)['has_figure'] != 'y') and v.scheme(C.show(f))[1] != 'none']
        return sorted(dict.fromkeys((free(reg) or free(fs)) + [f for f in free(fs) if first(f)]), key=lambda f: (not first(f), 
            C.show(f)['q_type'] in PICK, C.show(f)['stem'].lstrip().startswith('...'), bool(C.show(f)['case_id']), C.worth(f) < 1, C.worth(f) != usual, -int(C.show(f)['year']),
            -C.worth(f), v.scheme(C.show(f))[1] != 'own', -often[v.code_of(v.by[f])]))

    def kinds(fs):
        """the pattern codes of an idea's questions she may see (a kind only secret questions carry stays out), the best value points first: a written
        marking pattern, the rule behind an option, a bare key; inside each the kind that carried the most marks; a derivation,
        proof or mechanism counts one and a half, because its marks are won by the same steps every time"""
        n = collections.Counter()
        for f in fs:
            if usable(f):
                n[v.code_of(v.by[f])] += C.worth(f) * (1.5 if v.by[f]['q_type'] in ('DRV', 'PRF', 'MEC') else 1)
        return sorted((c for c in n if c and v.reg[c].get('skeleton')), key=lambda c: (only_key(v.reg[c]['skeleton']), v.reg[c]['q_type'] in PICK, -n[c], c))

    def others(cs):
        """the line that names an idea's kinds whose value points aren't printed: the written ones, and MCQ kinds only where nothing is written. Names
        without numbers: beside the Bank a number would tell how many of a kind are kept back"""
        name = lambda c: v.reg[c]['name'].strip().rstrip('.')
        pen, pick = [c for c in cs if v.reg[c]['q_type'] not in PICK], [c for c in cs if v.reg[c]['q_type'] in PICK]
        show = list(dict.fromkeys(map(name, pen or pick)))
        left = len(show) - NAMED if len(show) > NAMED + 1 else 0
        show = show[:NAMED] if left else show
        if left:
            show.append(f'{left} more of this sort')
        if pen and pick:
            show.append(f"{len(pick)} kind{'s' * (len(pick) != 1)} of MCQ or assertion-reason")
        return [f"    - *Also asked:* {'; '.join(show)}."] if pen or pick else []

    def once(new, before):
        """value points already printed under an earlier idea are pointed at, not printed again"""
        at, head = {}, None
        for l in '\n'.join(before).splitlines():
            h, m = re.match(r'### (\d+)\. ', l), re.match(r'(?:3\. \*\*Value points:\*\* |    - )(.{160,})$', l)
            head = h[1] if h else head
            if m and head:
                at.setdefault(m[1], head)
        out = []
        for l in new:
            m = re.match(r'(3\. \*\*Value points:\*\* |    - )(.+)$', l)
            out.append(f"{m[1]}{m[2].split(':', 1)[0]}: as under idea {at[m[2]]}." if m and m[2] in at else l)
        return out

    def points(k, most):
        """point 3: the value points of the idea's kinds, whole, without the papers they were read from"""
        out, cs, done = [], kinds(ideas[k]), set()
        for c in cs[:most]:
            t = NOTE_RE.sub(lambda m: '' if CITE.search(m.group(0)) else m.group(0), v.reg[c]['skeleton'])
            t = ' '.join('; '.join(s for s in segments(t) if not (CITE.search(s) or re.search(r'\bSQP\d{4}-\d{3}', s))).split()).rstrip(' .;')
            if t and not (out and only_key(t)):
                out.append(f"{v.reg[c]['name']}: {t}.")
                done.add(c)
        also = others([c for c in cs if c not in done])
        if len(out) > 1:
            return ['3. **Value points:**'] + [f'    - {t}' for t in out] + also
        return ['3. **Value points:** ' + (out[0] if out else 'all reserved for mocks.' if any(v.code_of(v.by[f]) for f in ideas[k]) else
                                           "no pattern code on this idea yet: the scheme lines of its questions, in the Bank.")] + also

    plain = lambda t: ' '.join(re.sub(r'\W+', ' ', NOTE_RE.sub(' ', t)).lower().split())
    told = {}                                    # a trap prints once in the Pack: its words -> the idea it stands under

    def traps(n, fs, room):
        """point 5: as many whole notes as fit"""
        new, there = {}, set()
        for c in kinds(fs):
            t = clean_trap(v, C.trap.get(c) or v.reg[c].get('traps'), set(fs), C.secret)
            if t and plain(t) in told:
                there.add(told[plain(t)])
            elif t:
                new.setdefault(plain(t), t)
        out = whole(new.values(), room)
        told.update({p: n for p, t in new.items() if t in out})
        return ' · '.join(out) or ', '.join(f'as under idea {i}' for i in sorted(there))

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
    syl = [t for t in v.syl.values() if t['chapter'] == ch]
    unasked = [t for t in syl if t['status'] == 'IN' and not any(v.by[f]['topic_id'] == t['topic_id'] for f in allreg)]
    named = reserved_uids(sub)   # read once: reading the ledger per row made a Pack take minutes (L-41)
    resv = sorted({c['instance_id'] for f in C.fams if C.reserved(f) for c in C.copies(f) if c['instance_id'] in named})
    series = sorted({f"{v.by[u]['year']} {v.by[u]['paper_code']}".rsplit('/', 1)[0] for u in resv})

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
            out.append(f"{sum(c.values())} {form(ty)}" + (f" ({fmt(m)} m)" if m else ''))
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
    # who gets a full entry and a model answer first: HIGH for 2027, then the order of this page
    deep = sorted((x[3] for x in table), key=lambda k: level(k)[0] != 'HIGH')
    full = set(deep[:nfull])
    rich = set([k for k in deep if k in full and models(ideas[k])][:RICH.get(sub, 8) if nrich is None else nrich])
    L.append("## Priorities\n")
    L.append(f"*Every idea of the chapter, the most marks first. A question is counted once, however many sets printed it; the base is {len(years)} mined board years ({span(years)}) "
             f"and {npapers} board papers, main and compartment. \"4 MCQ (1 m)\" means asked four times as an MCQ, usually for 1 mark."
             + (f" The papers of {', '.join(C.left_out())} were Term 2, half the syllabus, and left this chapter out, so they aren't counted here." if C.left_out() else '') + "*\n")
    L.append("*2027: an idea has the level of its topic in the tested forecast (\"What to learn first\"). Inside a topic the ideas that hold the first 60% of its expected marks keep that level and the "
             "others stand one lower; asked once or in one year only is never HIGH; under 0.1 expected marks a paper is LOW." + (" An idea outside the forecast is judged by the years it was asked in." if any(k not in LV for k in keys) else '') + "*\n" if LV else
             "*2027: HIGH = asked in three years or more and lately, MEDIUM = in two years, or twice lately, LOW = the rest.*\n")
    L.append("| # | Idea | Marks | Asked | Years | How it is asked | 2027 | Evidence |\n|---|---|---|---|---|---|---|---|")
    for n, (_, _, _, k, cells) in enumerate(table, 1):
        L.append(f"| {n} | " + ' | '.join(x.replace('|', '\\|') for x in cells) + ' |')
    L.append("\n## How this Pack was built\n")
    L.append(f"*Built by the Mining Instructor on {TODAY}, every number by code from the {subj} vault; based on {len(years)} mined board year{'s' * (len(years) != 1)} ({span(years)}), "
             f"{npapers} board papers, main and compartment, and the sample papers. Question text and scheme lines are the vault's, word for word, its maths in one line "
             f"(x^2, sqrt(3), vec(E), 3e7 = 3 × 10^7). *[note: …]* is the miner's reading note, not the board's words.*\n")
    L.append("**The counts.** A question counts once, however many sets printed it; a visually-impaired paper's own questions are counted apart; deleted syllabus is left out. "
             "Questions kept for mocks count in every number; their words and keys are never shown.\n")
    L.append("**An idea's points.** 1 weight · 2 the board's words · 3 what the schemes mark, for the kinds that carry the most marks, and, after *Also asked*, the other kinds by name, their answers in the Bank · 4 every form asked (sample papers "
             "counted in), simplest first, with a real example · 5 traps and accepted alternatives · 6 mined years without it · 7 the model question; where no scheme lines stand under it, they are in the Bank · "
             "8 the 2027 watch, its evidence on the page Priorities · 10 case passages · 11 the same kind in other sets and years. Point 9, the NCERT star lines, waits for the NCERT PDF (MI-00 D12). A point that isn't there has nothing to show."
             + (" An idea with points 1, 3, 4 and 8 only is one of those that carry the least; all its questions, with their scheme lines, are in the Bank." if len(full) < len(keys) else '') + "\n")
    L.append("## The chapter at a glance\n")
    L.append("**Weight** (average marks per main paper; OR = marks on the two sides of an internal choice, of which she answers one):\n")
    L.append("| Year | Papers | Compulsory | OR side A | OR side B |\n|---|---|---|---|---|")
    for y, (n, a, b, c) in W.items():
        L.append(f"| {y} | {n} | {a:.1f} | {b:.1f} | {c:.1f} |")
    if '2022' in W:
        L.append("\n*The 2022 papers were Term 2: half the syllabus" + (", and this chapter wasn't in it." if not any(W['2022'][1:]) else f", {40 if sub == 'MAT' else 35} marks in place of {80 if sub == 'MAT' else 70}, so that line can't be set beside the others.") + "*")
    L.append(f"\n**In all:** {base(allreg, allys, allps, allmk, once=True)}." + (f" Visually-impaired papers only: {len(allvio)} more." if allvio else ''))
    L.append("\n**Not asked in the mined years:** " + ('; '.join(f"{t['topic']} ({t['topic_id']})" for t in unasked) or 'every syllabus topic of the chapter has been asked') + '.')
    if deleted:
        L.append(f"\n**Deleted-syllabus questions** (counted apart, never taught): {len(deleted)}.")
    if resv:
        L.append(f"\n**Reserved for mocks: don't use:** {len({v.family(v.by[u]) for u in resv})} questions of this chapter (printed {len(resv)} times across the sets) in " + ', '.join(series) + " (every set of those series)" + (", and any single question held back for her papers" if os.path.exists(HELD) else '') + "; the Bank lists the reserved ones by uid.\n")
    else:
        L.append("\n**Reserved for mocks:** " + ("no series of this chapter; single questions held back for her papers are left out.\n" if os.path.exists(HELD) else
                 "none of this chapter's mined questions; the reserve years for this subject are not mined yet.\n"))

    # ---------- per section, per idea
    spare = {}                                   # model questions that stand without their scheme lines: their place in L and their whole text

    def entry(n, k):
        fs = ideas[k]
        reg, vio, ys, ps, mk, sqp = stats(fs)
        L.append(f"### {n}. {k[3]}\n")
        L.append("1. **Weight:** " + (f"{len(reg)}× in {len(ps)} of {npapers} papers, {len(ys)} of {len(years)} years ({span(ys)}), {fmt(mk)} mark{'s' * (mk != 1)}" if reg else
                                      f"not asked in the mined board years ({span(years)})")
                 + (f"; VI papers only {len(vio)}" if vio else '') + (f"; sample papers {len(sqp)}" if sqp else '') + '.')
        tw = collections.defaultdict(list)
        for f in reg + sqp:
            tw[v.by[f]['q_type']].append(f)
        w, _, why = level(k)
        if k not in full:                        # short entry; its questions and scheme lines are in the Bank
            L.extend(once(points(k, 1), L))
            L.append("4. **Forms asked:** " + ('; '.join(f"{form(t)} ({len(l)}), " + (f"e.g. {tag(simplest(l)[0])}" if simplest(l) else 'all reserved for mocks')
                                                         for t, l in sorted(tw.items(), key=lambda x: -len(x[1]))) or 'in VI papers only') + '.')
            L.append(f"8. **2027 watch:** {w}" + ('' if k in LV else f' ({why})') + '.\n')
            return
        # only the words of questions she may see: in Chemistry the command word is often the whole phrase
        written = [f for f in reg + sqp if not re.match(r'(?:select|choose) the (?:correct|most appropriate)|(?:then|they|its?|also)?\W*$', v.by[f]['command_verb'], re.I)]
        verbs = collections.Counter(as_printed(short(v.by[f]['command_verb'], 60)) for f in sorted(written, key=lambda f: v.by[f]['q_type'] in PICK) if not C.reserved(f))
        if verbs:
            L.append("2. **The board's words:** " + ', '.join(f'"{w}" ({c})' for w, c in verbs.most_common(4 if k in rich else 2)) + '.')
        L.extend(once(points(k, 2 if k in rich else 1), L))
        L.append("4. **Twists:**")
        forms = sorted(tw.items(), key=lambda x: min(v.marks(C.show(f)) or 9 for f in x[1]))
        more = forms[3:] if k not in rich and len(forms) > 4 else []
        for t, l in forms[:len(forms) - len(more)]:
            ex = simplest(l)
            L.append(f"    - {form(t)} ({len(l)}): " + ('all reserved for mocks' if not ex else 'the model question' if ex[0] == (models(fs) or [''])[0] else quote(ex[0], full=False, n=70) if k in rich else tag(ex[0])))
        if more:
            L.append(f"    - {len(more)} more forms in the Bank: " + ', '.join(f"{form(t)} ({len(l)})" for t, l in more))
        note = traps(n, fs, 300 if k in rich else 200)
        own = [f"{label(C.show(f))}: {C.warn[C.show(f)['instance_id']]} *(instructor's note)*" for f in fs if usable(f) and C.show(f)['instance_id'] in C.warn]
        note = ' · '.join([note] * bool(note) + own)
        if note:
            L.append(f"5. **Traps:** {note}.")
        missing = [y for y in years if y not in ys]
        if missing:
            L.append("6. **Not asked in:** " + ', '.join(missing) + '.')
        cand = models(fs)
        if cand:
            answer = '\n'.join(["7. **Model question:** " + quote(cand[0])] + scheme_lines(cand[0])[0])
            if k not in rich:
                spare[k] = len(L), answer
            L.append(answer if k in rich else "7. **Model question:** " + quote(cand[0], full=False, n=120))
        else:
            L.append("7. **Model question:** none usable yet (every board question on it is reserved, figure-bound or has no scheme).")
        L.append(f"8. **2027 watch:** {w}" + ('' if k in LV else f' ({why})') + '.')
        cf = [f for f in reg if v.by[f]['case_id']]   # a reserved passage is never pointed at (L-43)
        if cf:
            cl = sorted({label(C.show(f)) for f in cf if not C.reserved(f)})
            if cl:
                L.append('10. **Case passages on it:** ' + '; '.join(cl[:4]) + f"; {len(cl) - 4} more in the Bank" * (len(cl) > 4) + '.')
        # the model question's own kind; where the kind has no second question, any other usable one of the idea
        like = v.code_of(v.by[cand[0]]) if cand else next(iter(kinds(fs)), '')
        twins = [f for f in fs if like and v.code_of(v.by[f]) == like and usable(f) and C.regular(f)]
        seen, side = set(), []
        for f in sorted(twins if len(twins) > 1 or sub == 'PHY' else cand, key=lambda f: -int(C.show(f)['year'])):
            if C.show(f)['paper_id'] not in seen:
                seen.add(C.show(f)['paper_id'])
                side.append(f)
        side = side[:3 if k in rich else 2]
        if len(side) >= 2:                       # the model question is already quoted under point 7: its label only
            L.append("11. **Twin lineup:** " + ' | '.join('the model question' if cand and f == cand[0] else
                                                          f"{tag(f)}: {short(C.show(f)['givens'] or C.show(f)['stem'], 70 if k in rich else 55)}" for f in side))
        L.append('')

    names = {}                                   # the sections with an idea here, and those a "see:" row points away from
    for s in keys + C.see:
        names.setdefault(s[0], s[1])
    for sno in sorted(names, key=place):
        L.append(f"\n## §{sno} {names[sno]}\n")
        L.extend(f"*{line}*\n" for s, _, line in C.see if s == sno)
        for n, k in enumerate(keys, 1):
            if k[0] == sno:
                entry(n, k)

    # ---------- per piece practice, per chapter lists
    L.append("\n## Practice sets by section\n*Board twins per question type, unreserved, simplest first; NCERT exercises come when the NCERT PDF is in a repository.*\n")
    secs = collections.OrderedDict()
    for k in keys:
        secs.setdefault(k[0], []).extend(ideas[k])
    for sno, fs in secs.items():
        byt = collections.defaultdict(list)
        for f in simplest(fs):
            if C.regular(f) and C.show(f)['has_figure'] != 'y':
                byt[C.show(f)['q_type']].append(f)
        L.append(f"- **§{sno}** " + ('; '.join(f"{TYPE.get(t, t)}: {tag(l[0])}" for t, l in sorted(byt.items())) or 'no unreserved figure-free board question yet') + '.')
    # what a list names (a kind, a relation, a key, a trap) comes from questions she may see only
    seen = [f for f in allreg if usable(f)]
    L.append("\n## The lock list (ranked by how often the board asked it; questions kept for mocks aren't counted here)\n")
    lock, rel = collections.Counter(), collections.defaultdict(list)
    for f in seen:
        r = C.show(f)
        c = v.code_of(r)
        if r['q_type'] in LOCK_TYPES:
            lock[(v.reg[c]['name'] if sub == 'PHY' and c else C.idea_of(f)[1], TYPE.get(r['q_type'], r['q_type']))] += 1
        elif r['q_type'] == 'NUM' and c and relation(v.reg[c]['skeleton']):
            rel[relation(v.reg[c]['skeleton'])].append(v.reg[c]['name'])
    byname = collections.OrderedDict()
    for (nm, t), c in lock.most_common():
        byname.setdefault(nm, []).append((t, c))
    for nm, ts in sorted(byname.items(), key=lambda x: -sum(c for _, c in x[1]))[:15 if sub == 'PHY' else 12]:
        L.append(f"- {nm} · " + ', '.join(f"{t} {c}×" for t, c in ts))
    if not lock:
        L.append("- No definition, derivation, reaction, structure or graph among the questions she may see.")
    if rel:
        L.append("\n**The relations its numericals use:**\n")
        for t, l in sorted(rel.items(), key=lambda x: (-len(x[1]), x[0]))[:10]:
            L.append(f"- {t} · {collections.Counter(l).most_common(1)[0][0]} · {len(l)}×")
    L.append("\n## MCQ and assertion-reason patterns\n")
    ar = collections.Counter()
    for f in seen:
        r = C.show(f)
        if r['q_type'] == 'AR':
            st, _ = v.scheme(r)
            m = re.search(r'\(([A-Da-d])\)', next((s['step_text'] for s in st if s['step_kind'] == 'key'), ''))
            if m:
                ar[m.group(1).upper()] += 1
    L.append(f"- MCQs asked: {tc['MCQ']}; assertion-reason: {tc['AR']}" + (", keys of those not kept for mocks: " + ', '.join(f'({k}) {n}' for k, n in sorted(ar.items())) if ar else '') + '.')
    mqf = {f for f in seen if C.show(f)['q_type'] in PICK}
    notes = [clean_trap(v, C.trap.get(c) or v.reg[c].get('traps'), mqf, C.secret) for c in sorted({v.code_of(C.show(f)) for f in mqf} - {''})]
    for t in [t for p, t in {plain(t): t for t in notes if t}.items() if p not in told][:6]:
        L.append(f"- {t}.")
    L.append("\n## Derivations and their syllabus limits (questions kept for mocks aren't counted here)\n")
    nlim = len(L)
    for t in syl:
        nd = sum(1 for f in seen if C.show(f)['q_type'] == 'DRV' and v.by[f]['topic_id'] == t['topic_id'])
        if t['status'] == 'DELETED':
            L.append(f"- {t['topic']}: not in the 2026-27 syllabus, so it isn't taught.")
        elif t['limitation'] or nd:
            L.append(f"- {t['topic']}: " + '; '.join([f"{nd} derivation question{'s' * (nd != 1)}"] * bool(nd) + [f"syllabus: {t['limitation']}"] * bool(t['limitation'])) + '.')
    if len(L) == nlim:
        L.append("- No derivation among the questions she may see, and the syllabus sets no limit on this chapter's topics.")
    L.append("\n## Question types and their marks\n")
    L.append("| Type | Asked | By marks |\n|---|---|---|")
    for t, n in tc.most_common():
        L.append(f"| {TYPE.get(t, t)} | {n} | " + ', '.join((f"{m} m × {c}" if m != '?' else f"part marks not printed × {c}") for m, c in sorted(tm[t].items(), key=lambda x: float(x[0]) if x[0] != '?' else 99)) + ' |')
    # room left over: the scheme lines of further model questions, in the same order of ideas
    size = lambda t: len(t.encode())
    room = CAP * 1024 - size(FRONT.sub('', '\n'.join(L) + '\n'))
    for k in deep:
        if k in spare and size(spare[k][1]) - size(L[spare[k][0]]) <= room:
            at, answer = spare[k]
            room -= size(answer) - size(L[at])
            L[at] = answer
    pack = '\n'.join(L) + '\n'

    # ---------- the Bank
    B = [f"# {subj} · Chapter {int(ch)} {C.name} · Chapter Bank\n",
         f"*Every usable board question of the chapter, grouped by idea, with its scheme lines word for word ({TODAY}; based on {len(years)} mined years, {', '.join(years)}). "
         "Reserved questions are listed by uid only, at the end" + ("; single questions held back for her own papers are left out" if os.path.exists(HELD) else '') + ". Text in *[note: …]* inside a scheme line is the miner's reading note (what the scheme drew, "
         "how its marks were printed), not the board's words.*\n"]
    for n, k in enumerate(keys, 1):
        B.append(f"\n## {n}. {k[3]} (§{k[0]})\n")
        fs = sorted((f for f in ideas[k] if usable(f)), key=lambda f: (-int(C.show(f)['year']), C.show(f)['paper_code']))
        for f in fs:
            B.append(f"- **{quote(f)}**" + (f" *[instructor's note: {C.warn[C.show(f)['instance_id']]}]*" if C.show(f)['instance_id'] in C.warn else '') + (f" (also in {len(C.board(f)) - 1} other set{'s' * (len(C.board(f)) != 2)})" if len(C.board(f)) > 1 else ''))
            sl, has = scheme_lines(f)
            B.extend(sl if has else ['    - *(no scheme lines in the vault: answer key not yet available)*'])
        if not fs:
            B.append('*All reserved for mocks.*')
    if resv:                                     # in one list, not under their ideas: a uid beside an idea tells what a mock asks
        B.append(LISTED)
        for p in sorted({v.by[u]['paper_id'] for u in resv}):
            B.append('- ' + ', '.join(u for u in resv if v.by[u]['paper_id'] == p))
    bank = '\n'.join(B) + '\n'

    pk = os.path.join(ROOT, 'packs', f'{subj} Ch {ch} Chapter Pack.md')
    bk = os.path.join(ROOT, 'packs', f'{subj} Ch {ch} Chapter Bank.md')
    os.makedirs(os.path.dirname(pk), exist_ok=True)
    same = lambda t: re.sub(r'20\d\d-\d\d-\d\d', '', t)
    for path, text in ((pk, pack), (bk, bank)):  # a file whose words haven't changed keeps its date: she needn't upload it again
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        if same(old) != same(text):
            open(path, 'w', encoding='utf-8').write(text)
    return pk, bk, used, C


LISTED = "\n## Reserved for mocks: don't use\n"


def enter(sub, ch, used):
    """pack_used.csv: what the new Pack and Bank quote takes the place of the chapter's old rows; returns how many old ones left"""
    pul, mine = os.path.join(LEDGERS, 'pack_used.csv'), f'{NAMES[sub]} Ch {ch}'
    pu = read_csv(pul)
    first = {}                                   # a uid quoted before keeps the date it was first quoted
    for r in pu:
        if r['pack'] == mine:
            first.setdefault(r['uid'], r['date'])
    at = next((i for i, r in enumerate(pu) if r['pack'] == mine), len(pu))
    before = sum(1 for r in pu[:at] if r['pack'] != mine)
    pu = [r for r in pu if r['pack'] != mine]
    pu[before:before] = [{'date': first.get(u, TODAY), 'pack': mine, 'uid': u} for u in sorted(used)]
    write_csv(pul, ['date', 'pack', 'uid'], pu)
    return len(set(first) - used)


CODE = r'(?:5[56]|65)(?:(?:/[A-Z0-9]{1,2}){1,2}|\([A-Z]\)(?:/[A-Z0-9])?|[A-Z0-9]{1,2})(?![A-Za-z0-9/])'
CITE = re.compile(r'\bSQP (20\d\d)-(\d\d)(?: Q(\d+))?|\b(?:T2-)?(20\d\d)(C?)((?:,? \(?(?i:main|compartment|compt|T2|Term 2)\b\)?,?)*)[ ,-]+(' + CODE
                  + r')(?: (compartment)\b)?(?:[ -]Q(\d+)([A-Z]?)((?:-\w+|\(\w[\w-]*\))*))?')
YEAR = r'\b(?:T2-)?20\d\dC?(?:,? \(?(?i:main|compartment|compt|T2|Term 2)\b\)?,?)*[ ,-]+'
MORE = re.compile('(' + YEAR + ')(' + CODE + ')((?:(?:, | and |, and )' + CODE + ')+)')
BARE = re.compile('(' + YEAR + ')' + CODE + r'|(?<![\w/.-])(?<!· )(?:5[56]|65)/(?:\w{1,2}/\w{1,2}|[A-Z]|\([A-Z]\)|\w{1,2}(?= Q\d))(?![\w/])')   # 65/2 alone may be a fraction
UNIT = re.compile(r'\b(?:no|incorrect|wrong|missing|without)\b.*\bunits?\b', re.I)   # a rule for every question of its kind, whichever paper it cites
ONE = re.compile(r'\bsic\b|=|\bkeys?\b|\boptions?\b|\baccept|\balternativ|\bschemes?\b|\bprint|\bawarded\b', re.I)   # a note about one question, not a rule of marking


def dated(t):
    """a list that gives the year once ("2024 5621, 5622", "2024 56/2/1 Q1; 56/2/2 Q1") gives it to every paper; a sample paper's id (SQP2526-042) reads SQP 2025-26"""
    t = re.sub(r'\b(?:20\d\d )?(?:SQP )?SQP(\d\d)(\d\d)-\d+(?:-(?=Q))?', r'SQP 20\1-\2', t)
    last = ['']

    def give(m):
        last.append(m.group(1) or last[-1])
        return m.group(0) if m.group(1) else last[-1] + m.group(0)
    return BARE.sub(give, MORE.sub(lambda m: m.group(1) + m.group(2) + ''.join(f', {m.group(1)}{c}' for c in re.findall(CODE, m.group(3))), t))


def cites(v, t, fams=()):
    """The papers and questions a registry note names, in every spelling the miner used ('2025 55/5/1 Q31(b)(i)', '2023-5553 Q2', 'T2-2022-5521-Q04-a',
    '2023 compt 55/C1 Q33', 'SQP 2025-26 Q18'): [(match, the name as the board prints it, paper id, the vault's rows)]. Without a question number the
    rows are those of `fams` in that paper."""
    if not hasattr(v, 'rows_of'):
        v.rows_of = collections.defaultdict(list)
        for r in v.I:
            v.rows_of[r['paper_id']].append(r)
    out = []
    for m in CITE.finditer(t):
        _, sqp, sq, year, comp, words, code, after, q, side, parts = m.groups()
        if sqp:
            out.append((m, m.group(0), '', [r for r in v.I if r['exam'] == 'SQP' and r['year'] == '20' + sqp and sq and r['q_no'].lstrip('0') == sq.lstrip('0')]))
            continue
        comp = comp or after or re.search('comp', words, re.I)
        pid = next((i for i in (f"{t2}{year}{c}-{re.sub('[^A-Z0-9]', '', code)}" for c in (['C', ''] if comp else ['', 'C']) for t2 in (['T2-'] if re.search('T2|Term', m.group(0)) else ['', 'T2-']))
                    if i in v.rows_of), '')
        rows, name = v.rows_of.get(pid, []), m.group(0)
        if pid:
            name = f"{year}{' compartment' if rows[0]['exam'] == 'COMPT' else ''}{' Term 2' if pid.startswith('T2') else ''} {rows[0]['paper_code']}"
            name += f" Q{int(q)}{side}" + (f'({parts[1:]})' if parts.startswith('-') else parts) if q else ''
        out.append((m, name, pid, [r for r in rows if (r['q_no'].lstrip('0') == q.lstrip('0') if q else v.family(r) in fams)]))
    return out


def clean_trap(v, t, fams, res):
    """A registry note as one idea may print it (L-43), its papers named as the board prints them (2023 56/5/1). A note belongs to a code, and one code can
    feed two ideas, so a part about a question of another idea is dropped; so is a part that tells about a secret question (`res`, its uids). A general
    rule of marking that only names such a question in brackets stays, without the name. A part that names no paper goes with the named parts beside it."""
    if not t or t.startswith('No trap printed'):
        return ''
    closed, parts, dropped = {u.rsplit('-Q', 1)[0] for u in res}, [], False
    for seg in segments(dated(t)):
        cs = []
        for m, name, pid, rows in cites(v, seg, fams):
            secret = any(r['instance_id'] in res for r in rows) or not rows and pid in closed
            cs.append((m, 'secret' if secret else 'other' if (pid or rows) and not any(v.family(r) in fams for r in rows) else 'free', name))
        kinds, before = {k for _, k, _ in cs}, lambda m: seg[:m.start()]
        about_one = ONE.search(CITE.sub(' ', seg)) if 'secret' in kinds else not UNIT.search(seg)
        gone = any(k != 'free' and before(m).count('(') <= before(m).count(')') for m, k, _ in cs) or cs and 'free' not in kinds and about_one
        for m, k, name in reversed(cs):          # a dropped name takes the part it points at with it ("Q33 B ii")
            seg = seg[:m.start()] + (name + seg[m.end():] if k == 'free' else re.sub(r'^(?: ?\((?:[A-Da-h]|[ivx]+)\)| (?:[A-Da-h]|[ivx]+)(?![\w.]))+', '', seg[m.end():]))
        dropped = dropped or bool(kinds - {'free'})
        parts.append((None if gone else ' '.join(seg.split()).strip(' .;:,'), bool(cs)))
    beside = lambda l: next((s for s, named in l if named), '')
    out = '; '.join(s for i, (s, named) in enumerate(parts) if s and (named or None not in (beside(parts[:i][::-1]), beside(parts[i + 1:]))))
    if dropped:                                  # what a dropped name or part leaves behind: half a bracket, loose separators, an empty bracket
        more = out.count('(') - out.count(')')
        out = out + ')' * more if more >= 0 else re.sub(r'\)(?=[^()]*$)', '', out, count=1)
        out = re.sub(r'\(\s*(?:(?:[;,]|and\b)\s*)+', '(', re.sub(r'(?:\s*(?:[;,]|\band))+\s*\)', ')', re.sub(r'([;,])(?:\s*[;,])+', r'\1', out)))
        out = re.sub(r'\s*\(\s*\)', '', out)
    return out


def shape(txt):
    """(ideas, full entries, model questions that stand with their scheme lines) of a finished Pack"""
    return tuple(len(re.findall(x, txt, re.M)) for x in (r'^### \d+\. ', r'^7\. \*\*Model question', r'^7\. \*\*Model question:\*\* .*\n    - '))


def gate(sub, ch, pk, used, C):
    """MI-07 §2 step 7"""
    v = C.v
    txt = open(pk).read()
    bank = open(pk.replace('Chapter Pack', 'Chapter Bank')).read()
    out = []
    res = reserved_uids(sub)
    n, full, answers = shape(txt)
    out.append((f'the vault is here and the chapter has ideas ({n})', bool(v.I) and n > 0, ''))
    bad = [u for u in used if u not in v.by or v.family(v.by[u]) in C.rfam or u in res]
    out.append(('every quoted uid real and unreserved', not bad, ', '.join(bad[:5])))
    out.append(('no "never asked"', 'never asked' not in txt.lower(), ''))
    bad = [u for u in used if v.deleted(v.by[u])]
    out.append(('no deleted-syllabus item', not bad, ', '.join(bad[:5])))
    # what is found from here on is counted, never printed: she can read this output
    shown = re.sub(r'(?m)^\*\*Reserved for mocks.*$', '', txt) + bank.split(LISTED)[0]
    papers, names = {v.by[u]['paper_id'] for u in res if u in v.by}, {label(v.by[u]).replace(' (VI paper)', '') for u in C.secret if u in v.by}
    bad = [1 for l in shown.splitlines() for _, _, pid, rows in cites(v, dated(l)) if pid in papers or any(r['instance_id'] in C.secret for r in rows)]
    bad += [1 for x in re.findall(r'(?:Board|Compartment) 20\d\d(?: \(Term 2\))? · [\w/]+ · Q[\w()-]+', shown) if x in names]
    out.append(('no note tells about a reserved or held question, no line points at one', not bad, f'{len(bad)} places' if bad else ''))
    bad = [u for u in used if u in C.kept or u in v.by and v.family(v.by[u]) in C.hfam]
    bad += [x for x in C.kept | {label(v.by[u]) for u in C.kept} if x in txt + bank and re.search(r'(?<![\w-])' + re.escape(x) + r'(?![\w(-])', txt + bank)]
    out.append(('no held question quoted or named, in the Pack or the Bank', not bad, f'{len(bad)} places' if bad else ''))
    flat = lambda t: re.sub(r'[^a-z0-9]+', '', t.lower())
    page = flat(txt) + ' ' + flat(bank)
    bad = [1 for f in C.fams if C.reserved(f) for x in {flat(c['stem'] + c['options']) for c in v.copies[f]} if len(x) > 60 and x in page]
    out.append(('no text of a reserved or held question', not bad, f'{len(bad)} places' if bad else ''))
    figs = [u for u in used if v.by[u]['has_figure'] == 'y']
    bad = [u for u in figs if label(v.by[u]) in txt and f"{label(v.by[u])} [" in txt and 'ask the instructor' not in txt.split(label(v.by[u]) + ' [', 1)[1][:2500]]
    out.append(('figure questions say "ask the instructor"', not bad, ', '.join(bad[:5])))
    lines = [l for l in txt.splitlines() if re.match(r'1\. \*\*Weight', l)]
    out.append(('every count carries its base', all('of ' in l or 'not asked' in l for l in lines), ''))
    rows = [[c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', l)[1:-1]] for l in (FRONT.search(txt) or [''])[0].splitlines() if re.match(r'\| \d+ \|', l)]
    heads = dict(re.findall(r'^### \d+\. (.+)$\n(?:(?!^### ).*\n)*?\d\. \*\*2027 watch:\*\* (\w+)', txt, re.M))
    marks = [float(r[2]) for r in rows]
    out.append((f'Priorities: all {len(heads)} ideas, the most marks first, each with the level of its 2027 watch',
                len(rows) == len(heads) == n and marks == sorted(marks, reverse=True)
                and all(heads.get(r[1].rsplit(' (§', 1)[0]) == r[6].strip('*') for r in rows), ''))
    kb, floor = body_kb(pk), answers <= FLOOR[0] and full <= FLOOR[1]
    out.append((f'size {kb:.1f} KB without the Priorities page, {len(txt.encode()) / 1024:.1f} KB with it (at most {CAP} KB; up to {MOST} KB only for a chapter that '
                f"can't hold {FLOOR[0]} model answers and {FLOOR[1]} full entries in {CAP}, MI-07 §4)", kb <= CAP or kb <= MOST and floor, ''))
    for what, ok, m in out:
        print(('PASS ' if ok else 'FAIL ') + what + (': ' + m if m else ''))
    return all(ok for _, ok, _ in out), kb


def main(sub, ch):
    C = chapter(sub, ch)
    n = len(C.ideas()[1])
    if not n:
        print('FAIL ' + ('no question of this chapter in the vault' if C.v.I else f'the vault of {NAMES[sub]} is not here (python3 tools/mi.py vaults)') + ': nothing written, no ledger touched')
        print('PACK GATE FAIL')
        return False
    # fewer ideas with the full treatment, then more short entries, until the Pack fits (L-31, L-35, L-41); the exception last
    a, f = (min(x, n) for x in FLOOR)
    tries = ([(r, n, CAP) for r in range(min(RICH.get(sub, 8), n), a - 1, -1)] + [(a, i, CAP) for i in range(n - 1, f - 1, -1)] + [(a, i, MOST) for i in range(f, 0, -1)])
    for nrich, nfull, most in tries:
        pk, bk, used, C = build(sub, ch, nrich, nfull)
        if body_kb(pk) <= most:
            break
    _, full, answers = shape(open(pk).read())
    ok, kb = gate(sub, ch, pk, used, C)
    print(f'model answers with their scheme lines: {answers} of {n} ideas; full entries: {full} of {n}' + (f'; EXCEPTION USED: over {CAP} KB, because {a} model answers and {f} full entries need it (MI-07 §4)' if kb > CAP else '')
          + (f'; even {MOST} KB hold no more full entries' if full < f else ''))
    if ok:                                       # a Pack that fails touches no ledger
        gone = enter(sub, ch, used)
        print(f'pack_used.csv: {len(used)} rows for this chapter' + (f'; {gone} rows of its last version are no longer quoted and left the ledger' if gone else ''))
    print('PACK GATE', 'PASS' if ok else 'FAIL', pk, f'{kb:.1f} KB; Bank {os.path.getsize(bk) / 1024:.1f} KB; quoted {len(used)}')
    return ok


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('usage: python3 instructor/tools/pack.py <PHY|CHE|MAT> <chapter, two digits>')
    sys.exit(0 if main(sys.argv[1], sys.argv[2]) else 1)
