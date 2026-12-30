#!/usr/bin/env python3
"""bank.py - "Kashvi · Physics 2027 · The most likely questions" (MI-00 D17 part 3) from the picks of bankpick.py.

    python3 -I instructor/tools/bank.py physics chemistry maths        builds the PDFs into instructor/predictions/2027/
    python3 instructor/tools/bank.py --ledger physics …                enters every question in served.csv as "bank 2027" (once)

First a page that says how to use it and the map of all topics with page numbers, then the questions topic by topic, then, from a new page,
the answers: every line of the printed scheme with its marks. A question is typeset from the vault's words where it stands on its own,
otherwise it is the board's own print (qrender.py)."""
import collections, csv, datetime, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
import priority, qrender, sheet                            # noqa: E402
from milib import Vault, label                             # noqa: E402
esc = sheet.esc; PRED = os.path.join(ROOT, 'instructor', 'predictions', '2027'); SERVED = os.path.join(ROOT, 'instructor', 'ledgers', 'served.csv')
WHY = 'bank 2027'

# the board's own directions and codes, as printed in its papers; code (D) differs between Physics and the other two
AR = ('Two statements are given, one labelled Assertion (A) and the other labelled Reason (R). Select the correct answer from the codes (A), (B), (C) and (D) as given below.',
      'Both Assertion (A) and Reason (R) are true and Reason (R) is the correct explanation of the Assertion (A).',
      'Both Assertion (A) and Reason (R) are true, but Reason (R) is not the correct explanation of the Assertion (A).', 'Assertion (A) is true, but Reason (R) is false.')
AR_D = dict(PHY='Assertion (A) is false and Reason (R) is also false.', CHE='Assertion (A) is false, but Reason (R) is true.', MAT='Assertion (A) is false, but Reason (R) is true.')


def ar_codes(sub):
    return '<div class="codes">' + ''.join(f'<div><b>({c})</b> {esc(t)}</div>' for c, t in zip('ABCD', AR[1:] + (AR_D[sub],))) + '</div>'



def shown(v, uids):
    """" (a), (b)(i)" when a question is shown with some of its parts only: the label says which"""
    x = v.by[uids[0]]; whole = [u for u, r in v.by.items() if (r['paper_id'], r['q_no'], r['side']) == (x['paper_id'], x['q_no'], x['side'])]
    if len(uids) < 2 or set(whole) <= set(uids):
        return ''
    out = []
    for u in uids:
        p = qrender.path(v.by[u])
        for k in range(1, len(p) + 1):                        # (i) in place of (i)(I), (i)(II), (i)(III) when all of them are here
            if {w for w in whole if qrender.path(v.by[w])[:k] == p[:k]} <= set(uids):
                p = p[:k]; break
        t = ''.join(f'({y})' for y in p); out += [t] if t and t not in out else []
    return ' ' + ', '.join(out)


def pictures(sub):
    """{uid: [the board's drawings of its scheme]}, from schemecrop.py"""
    p = os.path.join(ROOT, 'work', 'schemes', 'log.csv'); out = collections.defaultdict(list)
    if os.path.exists(p):
        for r in csv.DictReader(open(p, encoding='utf-8')):
            f = r.get('path') or f"figures/{r.get('sub', sub)}/MS-{r['uid']}-{r['k']}.png"
            if r.get('sub', sub) == sub and r['ok'] == 'y' and os.path.exists(os.path.join(ROOT, f)):
                out[r['uid']].append(dict(path=f, ok=True, same_as=r.get('same_as', ''), width_mm=float(r.get('width_mm') or 0) or width(f)))
    return out


def width(f):
    from PIL import Image
    return Image.open(os.path.join(ROOT, f)).width / 300 * 25.4


def years(y):
    y = sorted(set(y)); return ', '.join(y[:-1]) + ' and ' + y[-1] if len(y) > 1 else ''.join(y)


CSS = qrender.CSS + """<style>
body{counter-reset:none} .how{font-size:9.6pt;line-height:1.5;margin:0 0 3mm} .how p{margin:0 0 1.5mm} h1{margin-bottom:1.5mm} .map td{padding-top:.72mm;padding-bottom:.72mm} .map a,.src a,.kt a,.how a{color:#1757ac;text-decoration:none}
.topic{display:block} .topic b{margin-right:2mm} .q{margin-bottom:4.2mm} .q>.qn{font-size:9.6pt} .q>.qn i{display:block;font-style:normal;color:#1757ac;line-height:1.1} .src{margin-top:1mm} .codes{font-size:8.2pt;color:#444;line-height:1.36;margin:.6mm 0 0} .codes b{font-weight:normal}
.ans{margin:0 0 4.6mm} .kt{font-family:Inter,sans-serif;font-size:8.6pt;font-weight:600;margin:0 0 .6mm;break-after:avoid;break-inside:avoid} .kt span{font-weight:400;color:#666} .ans .step .t{font-size:9.9pt} .slip{font-size:9pt}
.atopic{font-family:Inter,sans-serif;font-size:9.4pt;font-weight:600;color:#1757ac;border-top:.4mm solid #1757ac;padding-top:1.2mm;margin:5.5mm 0 2mm;break-after:avoid}
</style>"""


def build(s):
    sub = priority.VAULT[s]; v = Vault(sub); pics = pictures(sub); name = f'Kashvi · {priority.NAME[s]} 2027 · The most likely questions'
    T = {r['topic_id']: r for r in csv.DictReader(open(os.path.join(PRED, f'{s}-topics.csv'), encoding='utf-8'))}
    B = list(csv.DictReader(open(os.path.join(PRED, f'bank-{s}.csv'), encoding='utf-8'))); G = collections.defaultdict(list)
    for r in B:
        G[r['topic_id']].append(r)
    want, stat = [], collections.Counter(); qs, an, bad = [], [], []
    for t in sorted(T.values(), key=lambda t: int(t['rank'])):
        if not G[t['topic_id']]:
            continue
        n = t['rank']; nm = priority.tname(s, t['topic'])
        qs.append(f'<div class="topic" id="t{n}"><b>{n} · {nm}</b><span class="chip {t["level"]}">{t["level"]}</span><div class="meta">Chapter {t["chapter"]} · {esc(priority.chapter(t["chapter_name"]) if callable(getattr(priority, "chapter", None)) else t["chapter_name"])}'
                  f' · expected {priority.few(float(t["marks_expected"])) if hasattr(priority, "few") else t["marks_expected"]} marks · chance {t["chance_on_one_paper"]} on one paper · asked in {t["years_asked"]} of {t["of_years"]} years</div></div>')
        an.append(f'<div class="atopic" id="at{n}">{n} · {nm}</div>')
        for r in G[t['topic_id']]:
            no = f"{n}.{r['item_no']}"; rows = [v.by[u] for u in r['uids'].split()]; srows = [v.by[u] for u in r['scheme_uids'].split()]
            body = qrender.question(v, rows, r['side']) if r['display'] == 'text' else None
            if body is None:
                fid = f"QN-{r['paper_id']}-Q{int(r['q_no']):02d}{r['side']}"
                if not os.path.exists(os.path.join(ROOT, 'figures', sub, fid + '.png')):
                    bad.append((r, fid)); continue
                body = qrender.crop(sub, fid); stat['pictures'] += 1
            else:
                stat['typeset'] += 1
                if rows[0]['stem'].startswith('Assertion (A)'):
                    body += ar_codes(sub)
            lab = r['label'] + shown(v, r['uids'].split())
            star = f' · <span class="star">★ asked in the same words in {years(r["star_years"].replace(",", " ").split())}</span>' if r['star_years'] else ''
            star = (' · the slip in the wording is the board’s' if r['display'] == 'text' and qrender.misprint(rows) else '') + star
            src = f'{esc(lab)} · {esc(priority.kname(r["kind"]))} · asked in {r["kind_years_asked"]} of {r["of_years"]} years{star} · <a href="#a{no}">answer</a>'
            qs.append(f'<div class="q{" long" if "crop tall" in body else ""}" id="q{no}"><span class="qn">{no}{"<i>★</i>" if r["star_years"] else ""}</span><span class="m">{qrender.marks(r["marks"])}</span>{body}<div class="src">{src}</div></div>')
            slip = f'<div class="slip"><b>Often lost:</b> {qrender.tx(sub, r["half_mark"])}</div>' if r['half_mark'] else ''
            m = qrender.marks(r['marks'])
            an.append(f'<div class="ans{" keep" if len(srows) < 3 else ""}" id="a{no}"><div class="kt">{no} <span>· {esc(lab)} · {m} mark{"" if m in ("1", "½") else "s"} · <a href="#q{no}">question</a></span></div>{qrender.slipnote(sub, rows)}{qrender.key(v, srows, pics)}{slip}</div>')
            stat['questions'] += 1; stat['stars'] += bool(r['star_years'])
    if bad:
        raise SystemExit(f'{s}: {len(bad)} questions have no picture yet, e.g. ' + ', '.join(b[1] for b in bad[:6]))
    lost = [t for t in T.values() if not G[t['topic_id']]]

    def front(P):
        pg = lambda k: f'<a href="#{k}">{P.get(k) or "000"}</a>'
        rows = ''.join(f'<tr><td class="n">{t["rank"]}</td><td>' + (f'<a href="#t{t["rank"]}">{priority.tname(s, t["topic"])}</a>' if G[t['topic_id']] else priority.tname(s, t['topic'])) + f'</td><td class="n">{t["chapter"]}</td><td><span class="chip {t["level"]}">{t["level"]}</span></td>'
                       f'<td class="n">{float(t["marks_expected"]):.1f}</td><td class="n">{t["chance_on_one_paper"]}</td><td class="n">{len(G[t["topic_id"]]) or "–"}</td><td class="n">{pg("t" + t["rank"]) if G[t["topic_id"]] else ""}</td><td class="n">{pg("at" + t["rank"]) if G[t["topic_id"]] else ""}</td><td><span class="box"></span></td></tr>'
                       for t in sorted(T.values(), key=lambda t: int(t['rank'])))
        return (f'<h1>{esc(name)}</h1><div class="how sans"><p>{stat["questions"]} real board questions, topic by topic, in the order that brings the most marks first. The answers, every line of the board’s marking scheme with its marks, '
                f'are the second half, from page {pg("answers")}.</p><p><b>How to use it.</b> Take a topic, answer its questions on paper with this closed, then open its answers and mark yourself line by line. Tick the topic once every question in it is right.</p>'
                f'<p><b>What the lines say.</b> Under each question stand the paper it comes from, its kind, and in how many of the {next(iter(T.values()))["of_years"]} years that kind was asked. <span class="star">★</span> marks a wording the board has used in three or more different years'
                f' ({stat["stars"]} here). A question on this list is likely, never promised: probabilities, not promises.</p></div>'
                f'<table class="list map"><thead><tr><th class="n">rank</th><th>topic</th><th class="n">chapter</th><th>level</th><th class="n">marks<br>expected</th><th class="n">chance on<br>one paper</th><th class="n">questions</th><th class="n">page</th><th class="n">answers<br>on page</th><th>done</th></tr></thead><tbody>{rows}</tbody></table>'
                + (f'<p class="small sans">No question is printed for {len(lost)} LOW topics (rank {", ".join(sorted((t["rank"] for t in lost), key=int))}). Learn them from NCERT.</p>' if lost else ''))
    out = os.path.join('instructor', 'predictions', '2027', name + '.pdf'); P = {}
    for draft in (True, False):
        body = CSS + front(P) + '<div class="newpage"></div>' + ''.join(qs) + ('<h1 class="newpage" id="answers">Answers</h1><p class="how sans">The board’s marking scheme line by line, with its marks on the right. '
               'Where the board has published no scheme for a question, that is said there, and a line with * is worked out. The grey words beside an answer letter repeat that option. Small grey notes in brackets tell where the board’s own print has a slip or was rounded.</p>') + ''.join(an)
        rep = sheet.pdf(body, out, kind='bank', cls='schola', left=name, right='', head_left='', head_right='', title=name, draft=draft); P = pages(os.path.join(ROOT, out))
    sheet.require(rep)
    print(name, dict(stat), 'pages', count(os.path.join(ROOT, out)), 'answers from page', P.get('answers'), '| MB', round(os.path.getsize(os.path.join(ROOT, out)) / 1e6, 1))
    return out


def count(path):
    import pymupdf
    return len(pymupdf.open(path))


def pages(path):
    import pymupdf
    d = pymupdf.open(path); return {k: x['page'] + 1 for k, x in d.resolve_names().items() if x.get('page') is not None and x['page'] >= 0}


def ledger(s):
    sub = priority.VAULT[s]; v = Vault(sub); L = list(csv.reader(open(SERVED, encoding='utf-8', newline=''))); have = {(r[1], r[2]) for r in L[1:]}; day = datetime.date.today().isoformat(); new = []
    for r in csv.DictReader(open(os.path.join(PRED, f'bank-{s}.csv'), encoding='utf-8')):
        for u in r['uids'].split():
            if (WHY, u) not in have:
                new.append([day, WHY, u, label(v.by[u]), qrender.marks(v.marks(v.by[u])).replace('½', '.5') if v.marks(v.by[u]) != .5 else '0.5', '']); have.add((WHY, u))
    with open(SERVED, 'a', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows(new)
    print(s, len(new), 'lines entered in served.csv as', WHY)


if __name__ == '__main__':
    a = sys.argv[1:]; led = '--ledger' in a
    for s in [x for x in a if not x.startswith('-')] or ['physics', 'chemistry', 'maths']:
        ledger(s) if led else build(s)
