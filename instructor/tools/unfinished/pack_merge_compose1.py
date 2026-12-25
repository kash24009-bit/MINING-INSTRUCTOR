"""composes the new pack.py from the old one's unchanged lines and new blocks (line numbers of the old file, 1-based, inclusive)"""
import sys
old = open(sys.argv[1], encoding='utf-8').read().split('\n')
keep = lambda a, b: '\n'.join(old[a - 1:b])
parts = []

parts.append('''"""Chapter Pack and Chapter Bank (INSTRUCTOR.md §6.1, MI-07). Every number is computed here.

  python3 instructor/tools/pack.py PHY 01            -> writes the idea map, the Pack, the Bank,
                                                        pack_used.csv rows, and runs the Pack gate
''' + keep(5, 10) + ''' A "see:<chapter>" row there
prints one pointer line under its section, for a section whose questions are filed under another chapter.

''' + keep(12, 22) + '''
Size (MI-07 §4): at most CAP KB. Who comes first when room is short: the ideas that are HIGH for 2027, then by the marks carried. All ideas keep
their full entry and as many as fit get the full treatment; then the last ones shrink to short entries (points 1, 3, 4, 8). A chapter that can't hold
4 model answers and 12 full entries in CAP may go up to MOST. Room left over goes to the scheme lines of further model questions, in the same order.
Secret questions: a question of the reserve (whole papers) or of instructor/ledgers/held-2027.csv (subject,uid,why) is counted in every weight and
frequency and never shown (MI-00 D11, D17): not its words, its kind, its key nor a note about it. Kept back with it are its copies and every question
of the chapter that prints the same question without being linked in the vault. The Bank lists the reserved ones by uid; held ones and the unlinked
repeats are never named, in the Pack, in the Bank or in this tool's output.
A chapter built again replaces its own rows in pack_used.csv. A lane of a parallel build (MI_LANE) writes that file locally in the
same way; the lane tool moves the rows.
"""''')
parts.append(keep(29, 41))
parts.append('''CAP, MOST, FLOOR = 34, 40, (4, 12)   # KB without the front page; the exception; the model answers and full entries the exception is for
LOCK_TYPES = {'DEF', 'DRV', 'DGM', 'GRF', 'NRX', 'RXN', 'STR', 'PRF'}   # the numericals' relations stand apart
PICK = ('MCQ', 'AR')                 # the scheme prints an option letter, not an answer
''')
parts.append(keep(44, 50))
parts.append('''NOTE_WORDS = re.compile(r'\\b(printed|drawn|pasted|legible|sic|this row|the paper|crop|image|no equation|names? not)\\b'
                        r'|\\binferred split|\\bof its own\\b|\\bis written\\b|\\bthis row\\b|\\b(above|below) (the arrow|it)\\b|\\bp\\d+\\b'
                        r'|^box\\b|\\bin the scheme\\b|\\bthe scheme (?:prints|writes)\\b|^figures?: |\\barrows?\\b|^cell \\d|^(?:the \\d )?beside\\b|^read as\\b|^see the first\\b', re.I)
''')
parts.append(keep(54, 63))
parts.append('''def segments(t):
    """the parts of a registry note or skeleton between its semicolons, brackets left whole"""
    return re.split(r';\\s+(?![^()]*\\))', ' '.join((t or '').split()))


def only_key(t):
    """does a skeleton say no more than "the right option"? ("key (1)", "1 mark for the correct option (...)", "test A alone; test R alone; ...")"""
    return not re.search(r'\\w', re.sub(r"\\b(?:INFERRED|key|only|printed|its|marks?|marked|not|no|working|is|are|the|an?|for|from|of|and|gives?|scheme|correct|right|option|answer"
                                      r"|1|test|r|alone|if|both|true|decide|whether|explains|judge|assertion|reason|separately|then|link)\\b", ' ', NOTE_RE.sub(' ', t), flags=re.I))


def relation(t):
    """the first relation a numerical's skeleton marks: "relation R = R0 A^(1/3) (1/2); ratio ..." -> "R = R0 A^(1/3)" """
    for s in segments(t):
        s = re.sub(r'\\s+\\([\\d/.]+(?:[ ,][^()]*)?\\)$', '', s)
        if re.search(r'\\S = \\S', s):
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


ASKING = re.compile(r'\\b(?:find|solve|the|following|of|given|that|by|when|where|is|are|for|an?|and|if|then|show|prove|obtain|write|in|to|with|hence|using|its|which|at|or|it|also|determine|verify)\\b')


def gist(r):
    """what a question asks, to know a repeat the vault doesn't link: the words and signs of its stem without part letter and asking words, and of its
    options, each in no order (another paper shuffles them)"""
    signs = lambda t: ' '.join(sorted(re.findall(r'[a-z]+|\\d+(?:\\.\\d+)?|[^\\sa-z0-9(),.;:?\\'"]', t)))
    stem = re.sub(r'^\\s*(?:or\\b\\s*:?\\s*)?(?:\\((?:[a-h]|[ivx]+)\\)\\s*)*', '', r['stem'].lower())
    return signs(ASKING.sub(' ', stem)), signs(re.sub(r'(?:^|\\|)\\s*\\(?[a-d]\\)', ' ', (r['options'] or '').lower()))

''')
parts.append(keep(65, 86))
parts.append('''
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
''')
parts.append(keep(114, 209))
parts.append('''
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
''')
parts.append(keep(210, 300))
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(parts) + '\n')
