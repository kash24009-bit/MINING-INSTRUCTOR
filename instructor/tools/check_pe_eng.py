#!/usr/bin/env python3
"""check_pe_eng.py - the second look at everything PE (048) and English (301) of the 2027 prediction (MI-00 D17 part 5). Written by a
session that built none of it: it uses none of the builders' code, only the vault tables with their corrections (tools/mi.py) and
the finished PDFs and Markdown files. What it prints is counts, PASS or FAIL; every detail goes to work/check/ (never committed),
because Kashvi sits the papers herself.
    paper <name> ...      front, sections, marks, every picture read by OCR against the vault, every KEY line against the scheme
    twice pe|eng          no question twice in papers, mocks and bank, whole or part by part, not in other words either
    quotes pe|eng         no question of a paper or mock in a Pack, a Bank or a list"""
import collections, csv, difflib, hashlib, io, json, math, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path[:0] = [os.path.join(ROOT, 'tools'), HERE]
import mi
mi.SUBJECTS['PHE'] = ('phe-instructions', 'PHE-VAULT', 'Physical Education (048)', 2); mi.SUBJECTS['ENG'] = ('ENGLISH-CORE-MINING-INSTRUCTONS-', 'ENG-VAULT', 'English Core (301)', 2)
OUT = os.path.join(ROOT, 'work', 'check'); os.makedirs(OUT, exist_ok=True)
FR = {'¼': .25, '½': .5, '¾': .75}
num = lambda x: float(x) if re.fullmatch(r'[\d.]+', x or '') else 0.
def val(t):
    m = re.fullmatch(r'(\d*)([¼½¾]?)', t); return (int(m[1] or 0) + FR.get(m[2], 0)) if m and t else None
fold = lambda t: (t or '').lower().replace('ﬁ', 'fi').replace('ﬂ', 'fl').replace('ﬀ', 'ff').replace('’', "'").replace('‘', "'")
words = lambda t: re.findall(r'[a-z0-9]{2,}', fold(t).replace("'", ''))
bare = lambda t: re.sub(r'\[[^\]]*\]|\([^()]*\bsic\b[^()]*\)', ' ', t or '')

class Vault:
    def __init__(s, sub):
        s.sub = sub; s.I = mi.load_table(sub, 'l1/INSTANCES.csv'); s.by = {r['instance_id']: r for r in s.I}; s.st = collections.defaultdict(list)
        for x in mi.load_table(sub, 'l1/STEP-AWARDS.csv'): s.st[x['instance_id']].append(x)
        for v in s.st.values(): v.sort(key=lambda x: num(x['step_no']))
        s.case = {r['case_id']: r for r in mi.load_table(sub, 'l1/CASES.csv')}; s.syl = {r['topic_id']: r for r in mi.load_table(sub, 'j/SYLLABUS.csv')}
        s.bp = {r['paper_id']: r for r in mi.load_table(sub, 'l1/BLUEPRINTS.csv')}
    def steps(s, r):                                         # its own lines, or those of the question it repeats
        seen = set()
        while r and r['instance_id'] not in seen:
            if s.st.get(r['instance_id']): return s.st[r['instance_id']]
            seen.add(r['instance_id']); r = s.by.get(r['rel_to'])
        return []
    def rows(s, uid):
        """PE: 2026-75-Q07 · English: 2026-111-Q07A, 2026-111-Q10-iii"""
        p, q, side, part = re.fullmatch(r'(.+)-Q(\d\d)([AB]?)(?:-([ivx]+|[a-f]))?', uid).groups()
        return [r for r in s.I if r['paper_id'] == p and int(r['q_no']) == int(q) and r['vi_alt'] != 'y' and (s.sub == 'PHE' or r['side'] == side and (not part or r['part'].lower() == part))]
_V = {}
def vault(sub): return _V.setdefault(sub, None) or _V.update({sub: Vault(sub)}) or _V[sub]

def plan(name):
    """the question behind every place of a paper: [(place, uid)]"""
    sub = 'PHE' if ' PE ' in name else 'ENG'; P = json.load(open(os.path.join(ROOT, 'instructor/predictions/2027', 'pe-plan.json' if sub == 'PHE' else 'eng-plan.json'))); key = name.split()[-1]; V = vault(sub); rom = 'i ii iii iv v vi'.split()
    if name.startswith('Mock'):
        pid = P['mocks'][key]; R = [r for r in V.I if r['paper_id'] == pid and r['vi_alt'] != 'y']
        if sub == 'PHE': return sub, [(str(q), f'{pid}-Q{q:02d}') for q in sorted({int(r['q_no']) for r in R})]
        g = sorted({(int(r['q_no']), r['side'], rom.index(r['part'].lower()) if int(r['q_no']) in (10, 11) else -1) for r in R})
        return sub, [(f'{q}' + (f' ({s})' if s else f' ({rom[p]})' if p >= 0 else ''), f'{pid}-Q{q:02d}{s}' + (f'-{rom[p]}' if p >= 0 else '')) for q, s, p in g]
    o = P['papers'][key]
    if sub == 'PHE': return sub, [(str(i), u) for i, u in enumerate(o, 1)]
    return sub, [(q if int(q) < 3 else f'{q} ({rom[i]})' if q in ('10', '11') else f'{q} ({"AB"[i]})', u) for q in map(str, range(1, 14)) for i, u in enumerate(o[q])]

def bankpdf(sub): return os.path.join(ROOT, 'instructor/predictions/2027', f"Kashvi · {'PE' if sub == 'PHE' else 'English'} 2027 · The most likely questions.pdf")
def path(name): return os.path.join(ROOT, 'papers/mocks' if name.startswith('Mock') else 'papers/predictions-2027', name + '.pdf')

def pictures(pdf, places):
    """every picture of the paper under the place whose label stands left of it, in reading order: {place: [PIL images]}"""
    import pymupdf
    from PIL import Image
    d = pymupdf.open(pdf) if isinstance(pdf, str) else pdf; got = collections.defaultdict(list); cur = None; q = 0; seen = []; edge = []
    for n, p in enumerate(d, 1):
        ev = []; W, H = p.rect.width, p.rect.height
        for x0, y0, x1, y1, t, *_ in p.get_text('words'):
            if x0 < 60 and re.fullmatch(r'\d{1,3}\.|\((?:[AB]|[ivx]+)\)', t) and y0 < H - 45: ev.append((y0, 0, t))
        for i in p.get_image_info(xrefs=True): ev.append((i['bbox'][1] + 6, 1, i))      # the label stands a hair above its picture
        for y, k, x in sorted(ev, key=lambda e: (e[0], e[1])):
            if k == 0:
                if x[0] != '(': q = int(x[:-1]); cur = str(q)
                else: cur = f'{q} {x}'
                seen.append(cur)
            else:
                b = x['bbox']; im = Image.open(io.BytesIO(d.extract_image(x['xref'])['image'])).convert('L'); got[cur].append(im)
                if b[1] < 0: got[cur].pop(); continue                            # the rest of a picture that began on the page before
                over = b[3] > H - 40                                              # runs over the page end: is the row where it is sliced white?
                if over:
                    nx = next((j['bbox'] for j in d[n].get_image_info(xrefs=True) if j['xref'] == x['xref']), None) if n < len(d) else None
                    if nx: a = (42.5 - nx[1]) / (nx[3] - nx[1]) * im.height; band = im.crop((0, max(0, int(a) - 2), im.width, int(a) + 3)); over = min(band.getdata()) < 140
                if b[2] > W - 14 or over or b[0] < 40: edge.append((n, cur, [round(v) for v in b]))
    return got, seen, edge, len(d)

def typeset(d, want):
    """the text of the questions that are typed, not pictures: from their number to the next label or the source line"""
    out = {}; cur = None
    for p in d:
        H = p.rect.height; W = sorted([w for w in p.get_text('words') if 38 < w[1] < H - 42], key=lambda w: (round((w[1] + w[3]) / 2 / 4), w[0]))
        for w in W:
            if w[0] < 60 and re.fullmatch(r'\d{1,3}\.', w[4]): cur = w[4][:-1]; continue
            if cur in want: out[cur] = out.get(cur, '') + ' ' + w[4]
    return {k: re.split(r'(?:★ asked in \d years · )?Sample paper 2026-27 ·', v)[0] for k, v in out.items()}

def ocr(ims):
    from PIL import Image
    W = max(i.width for i in ims); pic = Image.new('L', (W + 40, sum(i.height for i in ims) + 40), 255); y = 20
    for i in ims: pic.paste(i, (20, y)); y += i.height
    b = io.BytesIO(); pic.save(b, 'PNG'); return subprocess.run(['tesseract', '-', '-', '--psm', '6', '--dpi', '240'], input=b.getvalue(), capture_output=True, env=dict(os.environ, OMP_THREAD_LIMIT='1')).stdout.decode()

def near_word(w, S, big):
    return w in S or w in big or len(w) > 4 and bool(difflib.get_close_matches(w, S, 1, .8))

def paper(name):
    import pymupdf
    sub, places = plan(name); V = vault(sub); f = path(name); log = []; bad = collections.Counter(); T = 70 if sub == 'PHE' else 80
    d = pymupdf.open(f); one = d[0].get_text(); allt = ''.join(p.get_text() for p in d); k = pymupdf.open(f[:-4] + ' KEY.pdf'); kt = ''.join(p.get_text() for p in k)
    need = ['Kashvi', 'Physical Education (048)' if sub == 'PHE' else 'English Core (301)', name, 'Time allowed: 3 hours', f'Maximum marks: {T}', 'Date:', 'Marks:']; flat = re.sub(r'\s+', ' ', one)
    miss = [x for x in need if x not in flat]; told = ' '.join(x['step_text'] + ' ' + x['alt_accepted'] for _, u in places for r in V.rows(u) for x in V.steps(r)).lower(); off = ('official' in allt.lower()) + (kt.lower().count('official') > told.count('official')); logo = sum(i['bbox'][3] < 190 for i in d[0].get_image_info())
    if not name.startswith('Mock') and 'probabilities, not promises' not in flat: miss.append('title line')
    bad['front'] = len(miss) + off + logo; log += [f'front lacks {miss}, official {off}, picture in the front {logo}'] * bool(bad['front'])
    if 'For your teacher: attach with your photographed answers. Don\'t open it before.' not in re.sub(r'\s+', ' ', kt).replace('’', "'"): bad['front'] += 1; log.append('KEY top line')
    # blueprint of the sample paper
    if sub == 'PHE':
        s = collections.Counter(V.rows(u)[0]['section'] for _, u in places); ok = [s[x] for x in 'ABCDE'] == [18, 6, 6, 3, 4]; tot = 18 * 1 + 5 * 2 + 5 * 3 + 3 * 4 + 3 * 5
    else:
        s = collections.Counter(int(p.split()[0]) for p, _ in places); ok = [s[q] for q in range(1, 14)] == [1, 1] + [2] * 7 + [6, 3, 2, 2]; tot = 12 + 10 + 4 + 4 + 5 + 5 + 6 + 4 + 6 + 10 + 4 + 5 + 5
    bad['blueprint'] = (not ok) + (tot != T); log += [f'blueprint {dict(s)} {tot}'] * bool(bad['blueprint'])
    M = lambda u: {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5}[V.rows(u)[0]['section']] if sub == 'PHE' else {1: 12, 2: 10, 3: 4, 4: 4, 5: 5, 6: 5, 7: 6, 8: 4, 9: 6, 10: 2, 11: 2, 12: 5, 13: 5}[int(re.search(r'-Q(\d\d)', u)[1])]
    add, np_ = compare(sub, V, places, d, k, bad, log, M, cached(f))
    open(os.path.join(OUT, name + '.txt'), 'w').write('\n'.join(log))
    hard = ('front', 'blueprint', 'places', 'edge', 'words', 'key places', 'key marks', 'key words', 'key alien', 'key source')
    print(f'{name}: {np_} + {len(k)} pages, {len(places)} questions, KEY marks {add:g} | ' + ', '.join(f'{x} {bad[x]}' for x in hard) + ' | ' + ('PASS' if not any(bad[x] for x in hard) else 'LOOK'))

MK = lambda sub, V: (lambda u: {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5}[V.rows(u)[0]['section']] if sub == 'PHE' else {1: 12, 2: 10, 3: 4, 4: 4, 5: 5, 6: 5, 7: 6, 8: 4, 9: 6, 10: 2, 11: 2, 12: 5, 13: 5}[int(re.search(r'-Q(\d\d)', u)[1])])
def bank(sub):
    """the bank's pictures and answers, as a paper's; its order is read off the answers' own source lines"""
    import pymupdf
    V = vault(sub); f = bankpdf(sub); d = pymupdf.open(f); a = next(i for i, p in enumerate(d) if re.search(r'^The answers$', p.get_text(), re.M)); q = pymupdf.open(); q.insert_pdf(d, to_page=a - 1); k = pymupdf.open(); k.insert_pdf(d, from_page=a); log = []; bad = collections.Counter()
    P = json.load(open(os.path.join(ROOT, 'instructor/predictions/2027', 'pe-plan.json' if sub == 'PHE' else 'eng-plan.json')))['bank']; by = {label(V.rows(u)[0], u): u for u in P}; order = {}
    for n, m, ws, how in key_lines(k):
        h = re.match(r'(\d{1,3}) · ([\d½¼¾]+) marks? ?(.*)', ' '.join(w[4] for w in ws))
        if h and int(h[1]) == len(order) + 1:
            u = next((by[l] for l in sorted(by, key=len, reverse=True) if h[3].startswith(l) and by[l] not in order.values()), None); order[h[1]] = u
    places = [(n, u) for n, u in order.items() if u]; bad['key places'] += len(P) - len(places); log.append(f'{len(P)} planned, {len(places)} found')
    add, np_ = compare(sub, V, places, q, k, bad, log, MK(sub, V), cached(f)); open(os.path.join(OUT, f'bank {sub}.txt'), 'w').write('\n'.join(log)); print(f'bank {sub}: {np_} + {len(k)} pages, {len(places)} of {len(P)} questions, KEY marks {add:g} | ' + ', '.join(f'{x} {bad[x]}' for x in ('places', 'edge', 'words', 'key places', 'key marks', 'key words', 'key alien', 'key source', 'typed')))

def cached(f):
    J = os.path.join(OUT, 'ocr.json'); return (json.load(open(J)) if os.path.exists(J) else {}).get(hashlib.sha256(open(f, 'rb').read()).hexdigest())
def compare(sub, V, places, d, k, bad, log, M, seen_before=None):
    # pictures against the vault's words
    got, seen, edge, np_ = pictures(d, places); typed = typeset(d, [p for p, _ in places if p not in got]); bad['typed'] = len(typed); bad['places'] = sum(p not in got and p not in typed for p, _ in places) + sum(p not in {x for x, _ in places} for p in got); bad['edge'] = len(edge); log += [f'at the edge {e}' for e in edge]
    if seen_before: txt = {p: t for p, t in seen_before.items() if p in got}
    else:
        with ThreadPoolExecutor(4) as ex: txt = dict(zip([p for p, _ in places if p in got], ex.map(lambda p: ocr(got[p]), [p for p, _ in places if p in got])))
    txt.update(typed)
    low = []
    for p, u in places:
        if p not in txt: log.append(f'no picture under {p}'); continue
        R = V.rows(u); vt = ' '.join(re.sub(r'(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]', '', bare(r['stem']), flags=re.I) + ' ' + bare(r['options']) for r in R); vw = words(vt); O = set(words(txt[p])); big = re.sub(r'[^a-z0-9]', '', fold(txt[p]))
        lost = [w for w in dict.fromkeys(vw) if not near_word(w, O, big)]; sh = 1 - len(lost) / max(1, len(set(vw))); end = [w for w in vw[-6:] if w in lost]; VW = set(vw); extra = [w for w in words(txt[p]) if len(w) > 3 and not near_word(w, VW, re.sub(r'[^a-z0-9]', '', fold(vt)))]
        log.append(f'{p} {u} words {sh:.2f} lost {lost[:14]} end lost {end} extra {len(extra)} {extra[:25] if sub == "PHE" or int(p.split()[0]) in (3, 4, 5, 6, 10, 11, 12, 13) else ""}')
        if sh < .85 or len(end) > 2: low.append(p)
    bad['words'] = len(low); log += [f'low {low}']
    # the KEY: every line of the scheme with its marks, nothing that the scheme does not say
    L = key_lines(k); B = key_blocks(L, [p for p, _ in places]); add = 0; wr = []; alien = []; src = []
    for p, u in places:
        b = B.get(p)
        if not b: bad['key places'] += 1; log.append(f'KEY has no {p}'); continue
        R = V.rows(u); st = [x for r in R for x in V.steps(r)]; m = sum(b['marks']); add += m; want = M(u)
        vm = sum(num(x['marks']) for x in st); sides = {r['side'] for r in R}
        if sub == 'PHE' and sides >= {'A', 'B'}: f_ = lambda s: sum(num(x['marks']) for r in R if r['side'] == s for x in V.steps(r)); vm2 = f_('') + max(f_('A'), f_('B')); both = f_('A') + f_('B') - max(f_('A'), f_('B'))
        else: vm2, both = vm, 0
        if abs(m - vm) > 1e-6 or abs(vm2 - want) > 1e-6 or b['head'] != want: bad['key marks'] += 1; log.append(f'KEY {p} {u}: printed {m}, scheme {vm}, question {want}, head {b["head"]}')
        K = words(b['text']); KS = set(K); kb = re.sub(r'[^a-z0-9]', '', fold(b['text']))
        for x in st:
            t = x['step_text']; o, dep, inn = [], 0, []
            for c in t:                                      # the board's words outside brackets must all be there; what stands in brackets may be the mine's note
                if c in '([': dep += 1
                if dep == 0: o.append(c)
                else: inn.append(c)
                if c in ')]' and dep: dep -= 1
            ow = [w for w in words(''.join(o)) if w not in ('ans', 'step', 'or') and not re.fullmatch(r'\d?marks?', w) and not near_word(w, KS, kb)]; iw = [w for w in words(''.join(inn)) if not near_word(w, KS, kb)]
            if ow: wr.append(p); log.append(f'KEY {p} {u} step {x["step_no"]}: outside brackets lost {ow} | {t[:300]}')
            if iw: log.append(f'  (brackets) KEY {p} step {x["step_no"]}: {iw} | {t[:300]}')
        allv = ' '.join(x['step_text'] + ' ' + x['alt_accepted'] for x in st) + ' ' + ' '.join(r['stem'] + ' ' + r['options'] + (' '.join(z['extra'] + ' ' + z['note'] for z in V.I if z['paper_id'] == r['paper_id'] and z['q_type'] == 'AR') if r['q_type'] == 'AR' and sub == 'PHE' else '') for r in R); AV = set(words(allv)); ab = re.sub(r'[^a-z0-9]', '', fold(allv)); al = [w for w in words(re.sub(r'\bAlso paid\b|\((?:[a-d]|[ivx]+)\) (?:first|second) choice|\((?:i|ii|iii|iv|v|vi|vii|viii|ix|x)\)', ' ', b['body'])) if not near_word(w, AV, ab)]
        if al: alien.append(p); log.append(f'KEY {p} {u}: words not in the vault {al}')
        lab = label(R[0], u)
        if lab not in b['head_text']: src.append(p); log.append(f'KEY {p}: source line {b["head_text"]!r} should hold {lab!r}')
    bad['key words'] = len(set(wr)); bad['key alien'] = len(alien); bad['key source'] = len(src)
    return add, np_

def label(r, u):
    pc = r['paper_code']; q = re.search(r'-Q(\d\d)([AB]?)(?:-([ivx]+|[a-f]))?', u); n = f'Q{int(q[1])}' + (f'({q[2]})' if q[2] else '') + (f'({q[3]})' if q[3] else '')
    return f'Sample paper 2026-27 · {n}' if r['exam'] == 'SQP' else f"{'Compartment' if r['exam'] == 'COMPT' else 'Board'} {r['year']}{' Term 2' if r['paper_id'].startswith('T2') else ''} · {pc} · {n}"

def key_lines(d):
    out = []
    for n, p in enumerate(d, 1):
        H = p.rect.height; W = [w for w in p.get_text('words') if 38 < w[1] < H - 42]; L = []
        size = [(sp['bbox'], sp['size']) for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for sp in l['spans'] if sp['text'].strip()]
        for w in sorted(W, key=lambda w: ((w[1] + w[3]) / 2, w[0])):
            m = (w[1] + w[3]) / 2
            if L and abs(m - L[-1][0]) < 4: L[-1][1].append(w)
            else: L.append([m, [w]])
        for m, ws in L:
            ws.sort(key=lambda w: w[0]); w = ws[0]; z = next((z for b, z in size if b[0] - 1 <= w[0] <= b[2] and b[1] - 1 <= (w[1] + w[3]) / 2 <= b[3] + 1), 11)
            out.append((n, m, ws, 'small' if z < 9.52 else 'slip' if z < 10.3 and w[0] > 51 else ''))
    return out

def key_blocks(L, places):
    """head line '7 · 1 mark Board 2024 · 75 · Q7 · topic', then the lines until the next head; a mark stands alone at the right edge"""
    B = {}; cur = None; P = set(places)
    for n, m, ws, how in L:
        t = ' '.join(w[4] for w in ws); h = re.match(r'(\d{1,3}(?: \((?:[AB]|[ivx]+)\))?) · ([\d½¼¾]+) marks? ?(.*)', t)
        if h and h[1] in P and h[1] not in B: cur = B[h[1]] = dict(head=val(h[2]), head_text=h[3], text='', body='', marks=[]); continue
        if re.match(r'Section [A-E]( ·.*)?$|Question \d+ · ', t): cur = None; continue
        if cur is None: continue
        r = [w for w in ws if w[0] > 500 and val(w[4]) is not None]; last = ws[-1] if ws else None
        if r and last is r[-1] and (len(ws) == 1 or last[0] - ws[-2][2] > 9): cur['marks'].append(val(last[4])); ws = ws[:-1]
        t = ' '.join(w[4] for w in ws); cur['text'] += ' ' + t
        cur[how or 'body'] = cur.get(how or 'body', '') + ' ' + t
    return B

STOPW = set('the a an of and or to in is are was were be been being for its it as by on with that this from at he she his her they their them him who which what how why not no into but any two three four five one point points following question questions given below answer about words explain describe discuss define write state name list mention briefly suitable example examples correct option choose select statement statements both all none only each between among do does did can could will would should may might have has had there these those your you we our us i my me also such than then when where while if so more most other another same first second third'.split())
def stem_(w):
    for e in ('ies', 'ing', 'es', 'ed', 's'):
        if w.endswith(e) and len(w) - len(e) >= 4: return w[:-len(e)] + ('y' if e == 'ies' else '')
    return w
def toks(t): return [stem_(w) for w in words(bare(t)) if w not in STOPW and not w.isdigit()]
def sets(sub):
    """{set: [(place, uid)]} of papers, mocks and bank"""
    P = json.load(open(os.path.join(ROOT, 'instructor/predictions/2027', 'pe-plan.json' if sub == 'PHE' else 'eng-plan.json'))); w = 'PE' if sub == 'PHE' else 'English'; S = {}
    for p in P['papers']: S[f'Prediction {p}'] = plan(f'Prediction paper {w} {p}')[1]
    for m in P['mocks']: S[f'Mock {m}'] = plan(f'Mock {w} {m}')[1]
    S['Bank'] = [(str(i), u) for i, u in enumerate(P['bank'], 1)]; return S

def asks(V, u):
    """what a question asks, demand by demand: [(words of the demand with its options, words of its answer, text, answer)]"""
    out = []
    for r in V.rows(u):
        st = ' '.join(x['step_text'] for x in V.steps(r)); ctx = V.case.get(r['case_id'], {}).get('context', '')
        q = re.sub(r'Given below are two statements.*?(?=Assertion)|In the context of the (?:above|given).*$|Read the .*? carefully[^.]*\.|Attempt any (?:one )?of the (?:two|following)[^.:]*[.:]', ' ', r['stem'], flags=re.I); out.append((toks(q + ' ' + r['options']), toks(st), q + (' || ' + r['options'] if r['options'] else ''), st, toks(q), ctx))
    return out

def twice(sub):
    """every pair of places that may ask the same thing, for a reader to judge: the demand or the answer shares its rare words"""
    V = vault(sub); S = sets(sub); A = {u: asks(V, u) for L in S.values() for _, u in L}; n = 0; df = collections.Counter()
    for u in A:
        for d in A[u]: n += 1; df.update(set(d[0] + d[1]))
    idf = lambda w: math.log((n + 1) / (df[w] + .5))
    def cos(a, b):
        a, b = set(a), set(b)
        if not a or not b: return 0, 0
        s = sum(idf(w) ** 2 for w in a & b); x, y = (sum(idf(w) ** 2 for w in z) for z in (a, b)); return s / math.sqrt(x * y), s / min(x, y)
    flat = [(s, p, u) for s, L in S.items() for p, u in L]; same = [(a, b) for i, a in enumerate(flat) for b in flat[:i] if a[2] == b[2]]; pairs = []
    for i, (s1, p1, u1) in enumerate(flat):
        for s2, p2, u2 in flat[:i]:
            if s1 == s2 and s1[0] in 'M': continue                                       # inside a mock: the board's own paper
            best = (0,)
            for j, x in enumerate(A[u1]):
                for k, y in enumerate(A[u2]):
                    c, inc = cos(x[4], y[4]); co, _ = cos(x[0], y[0]); an, ani = cos(x[1], y[1]); sc = max(c, co, .9 * inc if min(len(set(x[4])), len(set(y[4]))) > 1 else 0, an if min(len(set(x[1])), len(set(y[1]))) > 2 else 0)
                    if sc > best[0]: best = (sc, j, k, round(c, 2), round(co, 2), round(an, 2))
            if best[0] >= .42: pairs.append((round(best[0], 2), s1, p1, u1, s2, p2, u2, best[1:]))
    pairs.sort(reverse=True); cl = collections.Counter(); 
    with open(os.path.join(OUT, f'SECRET twice {sub}.txt'), 'w') as f:
        for sc, s1, p1, u1, s2, p2, u2, b in pairs:
            k = ' x '.join(sorted({s1.split()[0], s2.split()[0]})) if s1 != s2 else 'inside ' + s1.split()[0]; cl[k] += 1; x, y = A[u1][b[0]], A[u2][b[1]]
            f.write(f'### {sc} | {s1} {p1} {u1} part {b[0] + 1} | {s2} {p2} {u2} part {b[1] + 1} | demand {b[2]} with options {b[3]} answer {b[4]}\n1: {x[2][:420]}\n   -> {x[3][:260]}\n2: {y[2][:420]}\n   -> {y[3][:260]}\n')
    print(f'twice {sub}: {len(flat)} places, the same question twice {len(same)}; pairs to be read {len(pairs)}:', dict(cl)); print('by score', {t: sum(p[0] >= t for p in pairs) for t in (.9, .8, .7, .6, .5, .42)})

def sheets(pdf, tag, per=4, dpi=76, first=1, last=None, skip=()):
    """pages as pictures, four on a sheet (two by two), for a pair of eyes; returns the files"""
    import pymupdf
    from PIL import Image
    d = pymupdf.open(pdf); o = os.path.join(OUT, 'pages'); os.makedirs(o, exist_ok=True); ims = []; out = []
    for p in list(d)[first - 1:last]: x = p.get_pixmap(dpi=dpi); ims.append(Image.frombytes('RGB', (x.width, x.height), x.samples))
    for i in range(0, len(ims), per):
        g = ims[i:i + per]; w_, h_ = g[0].size; c = min(2, len(g)); r = (len(g) + 1) // 2; w = Image.new('RGB', (c * (w_ + 8) - 8, r * (h_ + 8) - 8), '#777')
        for j, a in enumerate(g): w.paste(a, ((j % 2) * (w_ + 8), (j // 2) * (h_ + 8)))
        f = os.path.join(o, f'{tag}-p{first + i:03d}.png'); w.quantize(32).save(f, optimize=True); out.append(f)
    return out

def side(name):
    """every question as it stands in the paper (its picture read by OCR) beside its KEY as printed there"""
    import pymupdf
    sub, places = plan(name); V = vault(sub); f = path(name); got, *_ = pictures(f, places); L = key_lines(pymupdf.open(f[:-4] + ' KEY.pdf')); P = {p for p, _ in places}; K = {}; cur = None
    for n, m, ws, how in L:
        t = ' '.join(w[4] for w in ws); h = re.match(r'(\d{1,3}(?: \((?:[AB]|[ivx]+)\))?) · ', t)
        if h and h[1] in P and h[1] not in K: cur = K[h[1]] = []
        elif re.match(r'Section [A-E]( ·.*)?$', t): cur = None
        if cur is not None: w = ws[-1]; cur.append(' '.join(x[4] for x in ws[:-1]) + f'   [{w[4]}]' if w[0] > 500 and val(w[4]) is not None and len(ws) > 1 else ('   ' if how else '') + t)
    txt = cached(f)
    if not txt:
        with ThreadPoolExecutor(4) as ex: txt = dict(zip([p for p, _ in places], ex.map(lambda p: ocr(got[p]) if p in got else '', [p for p, _ in places])))
    o = os.path.join(OUT, f'side {name}.txt')
    with open(o, 'w') as h:
        for p, u in places:
            fig = any(r['has_figure'] == 'y' for r in V.rows(u)); q = re.sub(r'\n\s*\n+', '\n', txt[p]).strip()
            h.write(f'===== {p} ({u}){" · has a figure or table: look at the page" if fig else ""}\nQUESTION\n{q}\nKEY\n' + '\n'.join(K.get(p, ['NO KEY'])) + '\n')
    print(f'side by side: {name}, {len(places)} questions, {os.path.getsize(o) // 1000} kB')

def texts(sub='ENG'):
    """the printed words of every place, read by OCR from the finished PDFs (kept in work/check/ocr.json, keyed by the PDF's sha256)"""
    import pymupdf
    J = os.path.join(OUT, 'ocr.json'); C = json.load(open(J)) if os.path.exists(J) else {}; S = sets(sub); w = 'PE' if sub == 'PHE' else 'English'; out = {}
    for n, L in S.items():
        f = bankpdf(sub) if n == 'Bank' else path(f'{"Prediction paper" if n[0] == "P" else "Mock"} {w} {n.split()[1]}'); h = hashlib.sha256(open(f, 'rb').read()).hexdigest()
        if h not in C:
            d = pymupdf.open(f)
            if n == 'Bank': a = next(i for i, p in enumerate(d) if re.search(r'^The answers$', p.get_text(), re.M)); q = pymupdf.open(); q.insert_pdf(d, to_page=a - 1); d = q
            got = pictures(d, L)[0]; ks = list(got)
            with ThreadPoolExecutor(4) as ex: C[h] = dict(zip(ks, ex.map(lambda k: ocr(got[k]), ks)))
            json.dump(C, open(J, 'w'))
        out[n] = C[h]
    return S, out

def chap(V, u):
    R = V.rows(u); c = [R[0]['chapter']] + [x for r in R for x in re.findall(r'\d\d', (re.search(r'also_chapter=([^;]*)', r['extra'] or '') or [0, ''])[1])]; return set(c)

def twice_eng():
    """passages and extracts by the lines they print (runs of four words), writing tasks by their situation, literature questions inside one chapter by their rare words"""
    V = vault('ENG'); S, T = texts(); Q = lambda u: int(re.search(r'-Q(\d\d)', u)[1]); flat = [(s, p, u) for s, L in S.items() for p, u in L]; bankno = {u: str(i) for i, u in enumerate(bank_order('ENG'), 1)}; pairs = []; same = sum(a[2] == b[2] for i, a in enumerate(flat) for b in flat[:i])
    def printed(s, p, u): return T[s].get(bankno[u] if s == 'Bank' else p, '')
    lit = [x for x in flat if Q(x[2]) > 6]; W = {x[2]: [(toks(re.sub(r'Attempt any (?:one )?of the (?:two|following)[^.:]*[.:]', ' ', r['stem']) + (' ' + r['options'] if Q(x[2]) < 10 else '')), r['stem'] + (' || ' + r['options'] if r['options'] else ''), ' '.join(z['step_text'] for z in V.steps(r)), r['part']) for r in V.rows(x[2])] for x in flat}
    sh = {}
    for s, p, u in flat:
        if Q(u) in (1, 2, 7, 8, 9): w = words(printed(s, p, u)); w = w[:len(w) if Q(u) < 3 else 140]; sh[u] = {tuple(w[i:i + 4]) for i in range(len(w) - 3)}
    kinds = collections.Counter()
    def add(k, sc, a, b, x, y): pairs.append((k, round(sc, 2), a, b, x, y)); kinds[(k, ' x '.join(sorted({a[0].split()[0], b[0].split()[0]})) if a[0] != b[0] else 'inside ' + a[0].split()[0])] += 1
    chdf = collections.defaultdict(collections.Counter); chn = collections.Counter()
    for r in V.I:
        if r['rel'] == 'origin' and int(r['q_no']) > 2: c = r['chapter'] if int(r['q_no']) > 6 else ('task', int(r['q_no'])); chdf[c].update(set(toks(r['stem']))); chn[c] += 1
    for i, a in enumerate(flat):
        for b in flat[:i]:
            if a[0] == b[0] and a[0][0] == 'M': continue
            qa, qb = Q(a[2]), Q(b[2])
            if qa in (1, 2, 7, 8, 9) and qb in (1, 2, 7, 8, 9):
                o = sh[a[2]] & sh[b[2]]; r = len(o) / max(1, min(len(sh[a[2]]), len(sh[b[2]])))
                if r > .12: add('lines', r, a, b, V.case.get(V.rows(a[2])[0]['case_id'], {}).get('context', '')[:300], V.case.get(V.rows(b[2])[0]['case_id'], {}).get('context', '')[:300]); continue
            if qa == qb and 3 <= qa <= 6:
                A, B = set(toks(printed(*a))) | set(W[a[2]][0][0]), set(toks(printed(*b))) | set(W[b[2]][0][0]); w_ = lambda x: math.log((chn['task', qa] + 1) / (chdf['task', qa][x] + .5)); r = sum(w_(x) for x in A & B) / max(1e-9, min(sum(w_(x) for x in A), sum(w_(x) for x in B)))
                if r >= .42: add('task', r, a, b, W[a[2]][0][1][:380], W[b[2]][0][1][:380])
            if qa > 6 and qb > 6 and chap(V, a[2]) & chap(V, b[2]) and not (qa in (7, 8, 9) and qb in (7, 8, 9)):
                c = min(chap(V, a[2]) & chap(V, b[2])); idf = lambda w: math.log((chn[c] + 1) / (chdf[c][w] + .5)); best = (0, None, None)
                for x in W[a[2]]:
                    for y in W[b[2]]:
                        A, B = set(x[0]), set(y[0]); z = sum(idf(w) for w in A & B); m = min(sum(idf(w) for w in A), sum(idf(w) for w in B)); r = z / m if m > 3 else 0
                        if r > best[0]: best = (r, x, y)
                if best[0] >= .4: add('ask', best[0], a, b, f'{best[1][3]} {best[1][1]}'[:420] + '\n   -> ' + best[1][2][:240], f'{best[2][3]} {best[2][1]}'[:420] + '\n   -> ' + best[2][2][:240])
    pairs.sort(key=lambda p: (p[0], -p[1]))
    with open(os.path.join(OUT, 'SECRET pairs English.txt'), 'w') as f:
        for n, (k, sc, a, b, x, y) in enumerate(pairs, 1): f.write(f'### pair {n} | {k} {sc} | {" ".join(a)} | {" ".join(b)}\n1: {x}\n2: {y}\n')
    print(f'twice ENG: {len(flat)} places, the same question twice {same}; pairs to be read {len(pairs)}'); [print('  ', *k, v) for k, v in sorted(kinds.items())]
    print('   by score', {k: {t: sum(p[0] == k and p[1] >= t for p in pairs) for t in (.9, .7, .6, .5, .4, .2, .05)} for k in ('lines', 'task', 'ask')})

def bank_order(sub):
    import pymupdf
    V = vault(sub); P = json.load(open(os.path.join(ROOT, 'instructor/predictions/2027', 'pe-plan.json' if sub == 'PHE' else 'eng-plan.json')))['bank']; by = {label(V.rows(u)[0], u): u for u in P}; d = pymupdf.open(bankpdf(sub)); a = next(i for i, p in enumerate(d) if re.search(r'^The answers$', p.get_text(), re.M)); k = pymupdf.open(); k.insert_pdf(d, from_page=a); o = []
    for n, m, ws, how in key_lines(k):
        h = re.match(r'(\d{1,3}) · ([\d½¼¾]+) marks? ?(.*)', ' '.join(w[4] for w in ws))
        if h and int(h[1]) == len(o) + 1: o.append(next((by[l] for l in sorted(by, key=len, reverse=True) if h[3].startswith(l) and by[l] not in o), None))
    return o

def quotes(sub, files=None):
    """no question of a prediction paper or mock stands in a Pack, a Bank or a list: runs of five words, and the whole demand when it is short.
    Prints totals only; which file and which question stay in work/check/."""
    import glob
    V = vault(sub); S = sets(sub); w = 'PE' if sub == 'PHE' else 'English'; hid = [(s, p, u) for s, L in S.items() if s != 'Bank' for p, u in L]; files = files or sorted(glob.glob(os.path.join(ROOT, 'packs', w + ' *.md'))); H = []
    for s, p, u in hid:
        for r in V.rows(u):
            st = re.sub(r'(Attempt|Answer) any (one )?of the (two|following)[^.:]*[.:]|Given below are two statements.*?(?=Assertion)|In the context of the.*$|Read the .*? carefully[^.]*\.', ' ', bare(r['stem']), flags=re.I); a = words(st); o = words(bare(r['options'])); 
            if len(toks(st)) + len(toks(r['options'])) < 3: continue
            H.append((s, p, u, r['part'], a, o, words(' '.join(x['step_text'] for x in V.steps(r)))))
    out = []; tot = collections.Counter()
    for f in files:
        t = words(open(f, encoding='utf-8').read()); run = {tuple(t[i:i + 5]) for i in range(len(t) - 4)}; flat = ' ' + ' '.join(t) + ' '
        for s, p, u, part, a, o, k in H:
            def share(z): g = [tuple(z[i:i + 5]) for i in range(len(z) - 4)]; return sum(x in run for x in g) / len(g) if g else None
            q = share(a); short = len(a) < 9 and len(toks(' '.join(a))) > 1 and ' ' + ' '.join(a) + ' ' in flat; op = share(o) if len(o) > 6 else None; an = share(k) if len(k) > 12 else None
            hit = short and (op is None or op > .5) or q is not None and len(a) >= 9 and q >= .6 or op is not None and op >= .8 and (q or 0) > .3
            if hit: tot['question', s.split()[0]] += 1; out.append(f'QUESTION {os.path.basename(f)} | {s} {p} {u} {part} | stem {q} options {op} answer {an} | {" ".join(a)[:160]}')
            elif an is not None and an >= .6: tot['answer', s.split()[0]] += 1; out.append(f'ANSWER {os.path.basename(f)} | {s} {p} {u} {part} | answer {an:.2f} | {" ".join(a)[:120]} -> {" ".join(k)[:160]}')
    open(os.path.join(OUT, f'SECRET quotes {w}.txt'), 'w').write('\n'.join(out)); print(f'quotes {w}: {len(files)} files against {len(hid)} questions of papers and mocks:', dict(tot) or 'none')
    return out

if __name__ == '__main__':
    c, a = sys.argv[1], sys.argv[2:]
    if c == 'paper':
        for n in a: paper(n)
    if c == 'bank': bank(a[0])
    if c == 'side':
        for n in a: side(n)
    if c == 'sheets':
        for n in a: print(n, len(sheets(path(n), n.replace(' ', '-'))), 'sheets')
    if c == 'quotes': quotes('PHE' if a[0] == 'pe' else 'ENG')
    if c == 'twice': twice('PHE') if a[0] == 'pe' else twice_eng()
