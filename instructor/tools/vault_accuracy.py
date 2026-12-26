# Vault accuracy check (instructor audit, 15 Dec 2026): vault question text and scheme lines against the source PDF text layer (OCR with tesseract where a page has none).
# Usage: python3 instructor/tools/vault_accuracy.py <MAT|CHE> <QP|MS> <paper_code>=<pdf path> ...
# Run tesseract-ocr (apt-get install tesseract-ocr) for scanned papers. Prints sha256 match with FILES, mean word recall, and every item below 0.85 with its missing words.
# accuracy check: vault text vs PDF text layer, per paper
import sys, os, re, subprocess, hashlib, collections, statistics
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mi import load_table
sub, kind = sys.argv[1], sys.argv[2]          # kind QP or MS
pairs = sys.argv[3:]                           # paper_code=path
I = load_table(sub, 'l1/INSTANCES.csv'); S = load_table(sub, 'l1/STEP-AWARDS.csv'); F = load_table(sub, 'l1/FILES.csv')
STOP = set('the and for with that this from are was were which what its into than then have has been will your their them they these those each other only also such'.split())
NOTATION = set('sqrt vec int lambda theta delta alpha beta gamma phi psi omega inf bar hat rho ohm deg log sin cos tan cot sec cosec det adj lim mol all sigma mu nu tau eta xi chi epsilon kappa zeta cdot times dot cross'.split())
# symbols the vault writes as words (22 Dec 2026)
NOTATION |= set('therefore because belongs triangle intersection union infinity square perpendicular angle parallel sic'.split())
NOTE = re.compile(r'\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)')
NOTE_W = re.compile(r'\b(printed|prints|drawn|pasted|sic|scheme|paper|crop|axis|axes|shaded|arrows?|marked|label\w*|beside|bracket|read|image|name)\b', re.I)
def words(t):
    t = t or ''
    if kind == 'MS': t = NOTE.sub(lambda m: ' ' if NOTE_W.search(m.group(0)) else m.group(0), t)   # the miner's notes
    t = re.sub(r'\[[^\]]*\]', ' ', t)                                  # drawn / figure notes
    t = re.sub(r'\([^)]*(printed|drawn|pasted|read|scheme|name not)[^)]*\)', ' ', t, flags=re.I)
    t = re.sub(r'\b\w*(?:[A-Z][a-z]?\d*){2,}\w*\b', ' ', t)             # chemical formulas: NaOH, PbSO4, CHO
    t = re.sub(r'\b\w*\d\w*\b', ' ', t)
    return [w for w in re.findall(r'[a-z]{3,}', t.lower()) if w not in STOP and w not in NOTATION]
def pages(path):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', path], capture_output=True, text=True).stdout).group(1))
    out = []
    for i in range(1, n+1):
        t = subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', path, '-'], capture_output=True, text=True).stdout
        if len(t.strip()) < 80:   # scanned page: OCR it
            import tempfile
            d = tempfile.mkdtemp()
            subprocess.run(['pdftoppm', '-f', str(i), '-l', str(i), '-r', '200', '-gray', '-png', path, d + '/p'], capture_output=True)
            im = [os.path.join(d, x) for x in os.listdir(d) if x.endswith('.png')]
            if im:
                t = subprocess.run(['tesseract', im[0], '-', '-l', 'eng'], capture_output=True, text=True).stdout
                OCR[0] += 1
        out.append(t)
    return out
OCR = [0]
_B = {}
def blob_ocr(path, pg, kind):
    import tempfile
    out = ''
    for q in ((pg, pg + 1) if kind == 'QP' else (pg,)):
        if (path, q) not in _B:
            d = tempfile.mkdtemp()
            subprocess.run(['pdftoppm', '-f', str(q), '-l', str(q), '-r', '170', '-gray', '-png', path, d + '/p'], capture_output=True)
            im = [os.path.join(d, x) for x in os.listdir(d)]
            _B[(path, q)] = re.sub(r'[^a-z]', '', subprocess.run(['tesseract', im[0], '-', '-l', 'eng'], capture_output=True, text=True).stdout.lower()) if im else ''
        out += _B[(path, q)]
    return out
for pc in pairs:
    code, path = pc.split('=', 1)
    sha = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    frows = [f for f in F if f['sha256'] == sha]
    fr = [f for f in F if f['paper_code'] == code and f['kind'] == kind]
    print(f'== {sub} {kind} {code}: sha256 matches FILES row: {bool(frows)}', (frows[0]['file_id'], frows[0]['name'][:40]) if frows else [ (f['name'][:40], f['sha256'][:10]) for f in fr], 'text_chars', frows[0]['text_chars'] if frows else '')
    P = pages(path)
    allw = collections.Counter(w for p in P for w in words(p))
    if kind == 'QP':
        rows = [r for r in I if r['paper_code'] == code and r['exam'] in ('MAIN','COMPT') and r['vi_alt'] != 'y' and frows and r['file_id'] == frows[0]['file_id']]
        items = [(r['instance_id'], (r['stem'] or '') + ' ' + (r['options'] or ''), r['source_page']) for r in rows]
    else:
        fid = frows[0]['file_id'] if frows else None
        st = [s for s in S if s['file_id'] == fid]
        items = [(s['award_id'], re.sub(r'\([^)]*(printed|drawn|pasted|scheme)[^)]*\)', ' ', s['step_text']), s['source_page']) for s in st]
    scores = []
    second = []
    low = []
    for uid, text, pg in items:
        w = words(text)
        if len(w) < 3: continue
        try: pg = int(float(pg))
        except: pg = None
        near = collections.Counter()
        if pg:
            for q in range(max(1, pg-1), min(len(P), pg+2)+1):
                near.update(words(P[q-1]))
        src = near if near else allw
        if kind == 'MS':   # scheme PDFs often lose the spaces between words: match letters with spaces ignored
            rng = range(max(1, pg-1), min(len(P), pg+2)+1) if pg else range(1, len(P)+1)
            blob = re.sub(r'[^a-z]', '', ' '.join(P[q-1] for q in rng).lower())
            hit = sum(1 for x in w if x in blob)
            src = collections.Counter({x: 1 for x in w if x in blob})
        else:
            hit = sum(1 for x in w if src[x] > 0)
        sc = hit / len(w)
        scores.append(sc)
        if sc < 0.85 and pg:   # second look: OCR of the page image (a text layer can lose words drawn as curves or in legacy fonts)
            blob2 = blob_ocr(path, pg, kind)
            still = [x for x in w if src[x] == 0 and x not in blob2]
            sc2 = 1 - len(still) / len(w)
            second.append((uid, round(sc, 2), round(sc2, 2)))
            scores[-1] = sc2
            sc = sc2
            for x in still: pass
            src = collections.Counter({x: 1 for x in w if x not in still})
        if sc < 0.85: low.append((round(sc, 2), uid, ' '.join(x for x in w if src[x]==0)[:120]))
    if scores:
        print(f'   OCR pages so far {OCR[0]}'); print(f'   items {len(scores)} · mean word recall {statistics.mean(scores):.3f} · median {statistics.median(scores):.3f} · below 0.85: {len(low)} (after a second look by OCR at {len(second)})')
    else:
        print('   no items matched this file')
    for x in sorted(low)[:12]: print('     ', x)
