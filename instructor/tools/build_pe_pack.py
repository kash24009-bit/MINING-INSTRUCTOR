#!/usr/bin/env python3
"""Build the PE (048) Board Pack and Question Bank from the mined vault, by code.

Usage: python3 -I build_pe_pack.py <unpacked-vault-dir> <out-dir>

Every question, option, mark and scheme line is copied from the vault (ERRATA applied).
Topics come from the vault's SYLLABUS, verified against the official 2026-27 syllabus at B06.
Only these are written by the builder and are labelled as such: two groupings for rows the
syllabus gives no single topic (◇, GROUPS below), the audit notes (AUDIT below), counts.
"""
import csv, os, re, sys, collections

V, OUT = sys.argv[1], sys.argv[2]
VAULT_NAME = sys.argv[3] if len(sys.argv) > 3 else "(vault)"
os.makedirs(OUT, exist_ok=True)

ID_COL = {"l1/FILES.csv": "file_id", "l1/BLUEPRINTS.csv": "paper_id", "l1/INSTANCES.csv": "instance_id",
          "l1/FIGURES.csv": "figure_id", "l1/FORMULAE.csv": "formula_id", "l1/CASES.csv": "case_id",
          "l1/STEP-AWARDS.csv": "award_id", "j/SYLLABUS.csv": "topic_id"}

def table(rel):
    rows = [dict(r) for r in csv.DictReader(open(os.path.join(V, rel), newline="", encoding="utf-8"))]
    er = list(csv.DictReader(open(os.path.join(V, "l1/ERRATA.csv"), newline="", encoding="utf-8")))
    idx = {r[ID_COL[rel]]: r for r in rows}
    for e in er:
        if os.path.basename(e["file"]) == os.path.basename(rel) and e["row_id"] in idx and e["field"] in idx[e["row_id"]]:
            idx[e["row_id"]][e["field"]] = e["new"]
    return rows

def fnum(x):
    try: return float(str(x or "").replace("½", ".5").strip())
    except ValueError: return None

def fm(x):
    x = float(x); return str(int(x)) if x == int(x) else ("%g" % x)

I = table("l1/INSTANCES.csv"); S = table("l1/STEP-AWARDS.csv"); B = {r["paper_id"]: r for r in table("l1/BLUEPRINTS.csv")}
FG = table("l1/FIGURES.csv"); SY = {r["topic_id"]: r for r in table("j/SYLLABUS.csv")}
FILES = {r["file_id"]: r for r in table("l1/FILES.csv")}

UNITS = {"01": ("I", "Management of Sporting Events"), "02": ("II", "Children and Women in Sports"),
         "03": ("III", "Yoga as Preventive Measure for Lifestyle Disease"),
         "04": ("IV", "Physical Education and Sports for CWSN (Children With Special Needs – Divyang)"),
         "05": ("V", "Sports and Nutrition"), "06": ("VI", "Test and Measurement in Sports"),
         "07": ("VII", "Physiology and Injuries in Sport"), "08": ("VIII", "Biomechanics and Sports"),
         "09": ("IX", "Psychology and Sports"), "10": ("X", "Training in Sports")}

# Builder groupings (◇) for rows the official syllabus gives no single Class XII topic.
PTOP = {"U-03-A": ("03", "Asanas across the unit: identify the asana, its pose or type, with no single lifestyle disease (the asana is in more than one 2026-27 list, or in none)")}
XTOP = {"X-04": "Disability and disorder: concept, types, causes, etiquette (Class XI Unit 4)",
        "X-06": "Somatotypes: endomorph, mesomorph, ectomorph (Class XI Unit 6)",
        "X-08": "Definition and importance of biomechanics (Class XI Unit 8)",
        "X-09": "Definition and importance of psychology (Class XI Unit 9)",
        "X-10": "Training load: overload, adaptation, recovery (Class XI Unit 10)"}
XMAP = {"SQP2627-048-Q14": "X-08", "SQP2627-048-Q15": "X-09", "SQP2627-048-Q17": "X-10", "T2-2022C-75-Q17-d2": "X-06"}
for _i in ["T2-2022-75-Q04-d1", "T2-2022-75-Q04-d2", "T2-2022-75-Q07", "T2-2022-75-Q09", "T2-2022-75-Q11-d1", "T2-2022-75-Q11-d2",
           "T2-2022C-75-Q02", "T2-2022C-75-Q03", "T2-2022C-75-Q08-d1", "T2-2022C-75-Q08-d2"]:
    XMAP[_i] = "X-04"

# Audit notes (by the builder, after checking the vault against the source PDFs and the subject).
AUDIT = {
    "2026C-757-Q10": "⚠ **Scheme slip.** The scheme prints “(C) 600 M – Run/Walk”, but in the paper 600 m run/walk is option **(B)**; (C) is Sit and reach, a flexibility test. Found by this audit and now recorded in the vault (ER-B06-001, Q-037). Take **(B) 600 m run/walk**.",
    "SQP2627-048-Q10": "⚠ **Scheme slip.** The scheme prints “D. Harvard”, but Harvard is option **(B)** in the paper (D is 100 m run). Take **(B) Harvard**.",
    "SQP2627-048-Q13": "⚠ **Doubtful key.** The scheme prints “C. Reaction”, but resistance to motion at the contact of two surfaces is **friction, option (B)**.",
    "2026C-757-Q31-iv": "⚠ The scheme prints both letters “(A) (D) Directing”. Supervision is the **directing** function: take **(D) Directing**.",
    "2026C-757-Q13": "⚠ **Doubtful key.** The scheme keys “(D) Speed Endurance” (letter and words agree, checked on the page), but speed endurance *is* a type of endurance (by duration), so no option is strictly “not a type”. Queued in the vault as Q-038. Learn the classification itself (by nature: basic, general, specific; by duration: speed, short-, medium-, long-term).",
    "2024C-75S-Q14": "⚠ **Doubtful key** (miners' Q-027): Matsyendrasana (B) is also performed sitting; the scheme keys (D) Mandukasana.",
    "T2-2022C-75-Q17-d2": "Note: endomorph and mesomorph are somatotypes, Class XI Unit 6 in the 2026-27 syllabus; the Class XII personality topic prints Jung and the Big Five only.",
    "2024-75-Q13": "Note: the scheme keys Shalabhasana. The official 2026-27 syllabus prints it only in the Diabetes list, so it sits under Diabetes (settles the miners' Q-026).",
    "SQP2627-048-Q33-a": "⚠ The sample paper's scheme answers a different set of sub-questions for Q33 (miners' Q-015): (a)–(d) below are as printed and do not all match the questions.",
    "2026-75-Q36-d2": "⚠ The scheme restates this demand as “How does a coach adopt different strategies…” (miners' Q-008); its lines are given as printed.",
    "2024-75-Q27": "Note (miners' Q-024): the scheme says “any one committee”, the paper asks “any two”; marks follow the paper.",
    "2024-75-Q28": "⚠ The scheme prints no procedure and no benefits here, only the list of back-pain asanas (miners' Q-025). Use NCERT for the procedure.",
    "2023-75-Q32A-d": "Note: the stem says “directly depends upon the mass”; by a = F/m acceleration is *inversely* proportional to mass. The scheme keys Acceleration.",
}

def unit_of(r):
    t = topic_of(r)
    if t in PTOP: return PTOP[t][0]
    if t in XTOP: return "X11"
    return SY[t]["chapter"]

def topic_of(r):
    if r["topic_id"]: return r["topic_id"]
    if r["chapter"] == "X11": return XMAP[r["instance_id"]]
    if r["chapter"] == "03": return "U-03-A"
    return ""

def topic_name(t):
    if t in PTOP: return "◇ " + PTOP[t][1]
    if t in XTOP: return XTOP[t]
    return SY[t]["topic"]

UNITS_ALL = dict(UNITS, X11=("XI-only", "Class XI content asked in these papers (not in the 2026-27 Class XII syllabus)"))
def anc(u): return "unit-x11" if u == "X11" else "unit-" + UNITS[u][0].lower()
def uname(u): return ("Unit " + UNITS[u][0] + " · " + UNITS[u][1]) if u in UNITS else UNITS_ALL[u][1]
NERR = len(list(csv.DictReader(open(os.path.join(V, "l1/ERRATA.csv"), newline="", encoding="utf-8"))))
def official_weight(u):
    src = next((r["source"] for r in SY.values() if r["chapter"] == u), "")
    m = re.search(r"weightage printed '([^']+)'", src)
    gm_ = next((r["group_marks"] for r in SY.values() if r["chapter"] == u), "")
    return (gm_ + (f" ({m.group(1)})" if m and "b*" in m.group(1) else "")) if gm_ else "—"
missing = [r["instance_id"] for r in I if not topic_of(r)]
assert not missing, missing

PAPER_NAME = {"SQP2627-048": "Sample Paper 2026-27", "2026-75": "2026 Main (75)", "2026C-757": "2026 Compartment (75/7)",
              "2025-75": "2025 Main (75)", "2025C-75S": "2025 Compartment (75/S)", "2024-75": "2024 Main (75)",
              "2024C-75S": "2024 Compartment (75/S)", "2023-75": "2023 Main (75)", "2023C-75": "2023 Compartment (75)",
              "T2-2022-75": "2022 Term 2 Main (75)", "T2-2022C-75": "2022 Term 2 Compartment (75)"}
SHORT = {"SQP2627-048": "SQP 26-27", "2026-75": "2026 M", "2026C-757": "2026 C", "2025-75": "2025 M", "2025C-75S": "2025 C",
         "2024-75": "2024 M", "2024C-75S": "2024 C", "2023-75": "2023 M", "2023C-75": "2023 C",
         "T2-2022-75": "2022 T2 M", "T2-2022C-75": "2022 T2 C"}
ORDER = list(PAPER_NAME)
BOARD = [p for p in ORDER if p != "SQP2627-048"]
YEAR = {p: B[p]["year"] for p in ORDER}
BOARD_YEARS = ["2022", "2023", "2024", "2025", "2026"]

def sec_marks(pid, section):
    for part in B[pid]["sections"].split(";"):
        s, rng, m = part.split(":")
        if s == section: return float(m)
    return None

sa = collections.defaultdict(list)
for s in S: sa[s["instance_id"]].append(s)
for k in sa: sa[k].sort(key=lambda s: int(s["step_no"]) if s["step_no"].isdigit() else 0)
figs = collections.defaultdict(list)
for f in FG: figs[f["instance_id"]].append(f)
ms_page_file = {}

# ---- blocks: one printed question (all its parts and OR sides); a VI alternative is its own block
blocks = collections.OrderedDict()
for r in I:
    blocks.setdefault((r["paper_id"], r["q_no"], r["vi_alt"] == "y"), []).append(r)

class Block:
    pass
BL = []
for (pid, qn, vi), rows in blocks.items():
    b = Block(); b.pid, b.qn, b.vi, b.rows = pid, qn, vi, rows
    b.section = rows[0]["section"]
    b.marks = sec_marks(pid, b.section) or fnum(rows[0]["q_marks_printed"]) or 0
    tc = collections.Counter(topic_of(r) for r in rows)
    b.topic = tc.most_common(1)[0][0]
    b.unit = PTOP[b.topic][0] if b.topic in PTOP else ("X11" if b.topic in XTOP else SY[b.topic]["chapter"])
    b.year = YEAR[pid]
    b.types = [r["q_type"] for r in rows]
    BL.append(b)

def opt_map(r):
    out = {}
    for o in r["options"].split("|"):
        m = re.match(r"\s*\(?([A-Da-d])\)\s*(.*)", o.strip())
        if m: out[m.group(1).upper()] = m.group(2).strip()
    return out

def norm_words(s):
    return [w for w in re.sub(r"[^a-z0-9 ]+", " ", s.lower()).split() if w not in STOP]
STOP = set("the a an of and or to in is are which following for its it be by on with any two three four five six one what your their this that from as at those these explain write describe briefly mention enlist list define discuss elucidate suggest state give example examples suitable sports sport also do you understand mean meant short note detail".split())

def strip_paren_tail(stem):
    return re.sub(r"\s*\([^()]*\)\s*$", "", stem).strip()

def full_question(rows):
    """The printed question once, from a block of demand rows (d1, d2, …)."""
    st = rows[0]["stem"]
    others = " ".join(re.sub(r"\([^()]*\)", " ", r["stem"]) for r in rows[1:]).lower()
    own = re.sub(r"\([^()]*\)", " ", st).lower()
    def rep(m):
        inner = m.group(1).strip()
        if inner.lower() in own or (len(inner.split()) <= 3 and inner.lower() not in others):  # miner's annotation such as "(bow legs)"
            return ""
        return " " + inner
    q = re.sub(r"\s*\(([^()]*)\)\s*$", rep, st)
    q = re.sub(r"^\(([^()]*)\)\s*", r"\1 ", q)
    q = re.sub(r"\s+", " ", q).strip()
    def nz(x): return " ".join(re.sub(r"[^a-z0-9]+", " ", re.sub(r"\(sic[^)]*\)", " ", x).lower()).split())
    for r in rows[1:]:   # a later demand printed only in its own row
        core = re.sub(r"\s+", " ", re.sub(r"\([^()]*\)", " ", r["stem"])).strip()
        if core and nz(core) not in nz(q):
            q = q + " " + core
    return q

def demand_label(r, full):
    st = r["stem"]
    nz = lambda x: " ".join(re.sub(r"[^a-z0-9]+", " ", re.sub(r"\(sic[^)]*\)", " ", x).lower()).split())
    core = re.sub(r"\s+", " ", re.sub(r"\([^()]*\)", " ", st)).strip()
    m = re.search(r"\(([^()]*)\)\s*$", st)
    if m and m.group(1).strip().lower() != "sic" and (len(m.group(1).split()) <= 3 or m.group(1).strip().lower() in core.lower()):
        return m.group(1).strip()
    if core and nz(core) != nz(full) and len(core) < len(full): return core
    return None

def answer_lines(r):
    out = []
    om = opt_map(r)
    for s in sa[r["instance_id"]]:
        t = s["step_text"].strip()
        m = re.match(r"^\(?([A-D])\)?(?:\s|$)", t)
        if s["step_kind"] == "key" and m and r["instance_id"] not in AUDIT and om.get(m.group(1)) and om[m.group(1)].lower()[:12] not in t.lower():
            t = f"({m.group(1)}) {om[m.group(1)]}" + (t[len(m.group(0)) - 1:] if len(t) > len(m.group(0)) else "")
            t = t.replace(f"({m.group(1)}) {om[m.group(1)]}(", f"({m.group(1)}) {om[m.group(1)]} (")
        mk = fnum(s["marks"])
        out.append(f"  - {t}" + (f" — **{fm(mk)}**" if mk else ""))
    return out

def fig_lines(r):
    out = []
    for f in figs.get(r["instance_id"], []):
        if f["printed_or_demanded"] == "printed":
            out.append(f"  > 🖼 *Figure in the paper (p. {f['source_page']}): {f['description']}* — practise this one with the paper open.")
        else:
            out.append(f"  > ✏️ *The answer must include a {f['fig_type']}*" + (f": {f['description']}" if f['description'] else "") + ".")
    return out

def render_block(b, label_level="####"):
    rows = b.rows
    head = f"{label_level} {PAPER_NAME[b.pid]} · Q{b.qn}" + (" · VI alternative" if b.vi else "") + f" · {fm(b.marks)} mark{'s' if b.marks != 1 else ''}"
    tags = sorted({r['q_type'] for r in rows})
    head += f" · {'/'.join(tags)}"
    L = [head, ""]
    if b.vi:
        L.append("*Printed for visually impaired candidates in place of the question above it in the paper; a real board question.*")
        L.append("")
    demand = all(r["part"].startswith("d") for r in rows) and len(rows) > 1
    if demand:
        q = full_question(rows)
        L.append(q); L.append("")
        for r in rows: L += fig_lines(r)
        if any(figs.get(r["instance_id"]) for r in rows): L.append("")
        L.append("**Answer (marking scheme, word for word):**")
        for r in rows:
            lab = demand_label(r, q)
            mk = sum(fnum(s["marks"]) or 0 for s in sa[r["instance_id"]])
            L.append(f"- *{lab or 'part ' + r['part'][1:]}* ({fm(mk)})")
            L += ["  " + x for x in answer_lines(r)]
            if r["instance_id"] in AUDIT: L.append(f"  > {AUDIT[r['instance_id']]}")
        L.append("")
    else:
        stems = [r["stem"] for r in rows]
        lead = ""
        if len(rows) > 1:
            pre = os.path.commonprefix(stems)
            pre = pre[:pre.rfind(" ")] if " " in pre else ""
            if len(pre) >= 20: lead = pre.strip()
        if lead: L.append(lead); L.append("")
        for r in rows:
            st = r["stem"][len(lead):].strip() if lead else r["stem"].strip()
            part = r["part"]
            side = r["side"]
            if len(rows) > 1:
                pl = f"**({part})**" if part and not re.match(r"^\(", st) and f"({part})" not in st else ""
                if side == "B": L.append("*— OR —*")
                L.append(f"{pl} {st}".strip())
            else:
                L.append(st)
            om = opt_map(r)
            if om:
                L.append("")
                L.append("  " + " · ".join(f"({k}) {v}" for k, v in om.items()))
            L += fig_lines(r)
            L.append("")
            L.append("  **Answer:**" if len(sa[r["instance_id"]]) <= 1 and om else "  **Answer (marking scheme, word for word):**")
            L += answer_lines(r)
            if r["instance_id"] in AUDIT: L.append(f"  > {AUDIT[r['instance_id']]}")
            L.append("")
    proof = ", ".join(sorted({f"p. {r['source_page']}" for r in rows}, key=lambda x: int(re.sub(r'\D', '', x) or 0)))
    L.append(f"<sub>source: {PAPER_NAME[b.pid]} paper {proof} · vault ids {rows[0]['instance_id']}{' …' if len(rows) > 1 else ''}</sub>")
    L.append("")
    return L

# ------------------------------------------------------------------ statistics
def topics_in_unit(u):
    if u == "X11": return [t for t in XTOP if tblocks.get(t)]
    ts = sorted(t for t, r in SY.items() if r["chapter"] == u) + [t for t, (uu, _) in PTOP.items() if uu == u]
    return ts

tblocks = collections.defaultdict(list)
for b in BL: tblocks[b.topic].append(b)

def tstats(t):
    bs = tblocks.get(t, [])
    reg = [b for b in bs if not b.vi]
    yrs = sorted({b.year for b in reg if b.pid in BOARD})
    papers = sorted({b.pid for b in reg if b.pid in BOARD}, key=ORDER.index)
    marks = sum(b.marks for b in reg if b.pid in BOARD)
    sqp = [b for b in reg if b.pid == "SQP2627-048"]
    by_m = collections.Counter(fm(b.marks) for b in reg)
    vi_only = [b for b in bs if b.vi]
    return dict(yrs=yrs, papers=papers, marks=marks, sqp=sqp, by_m=by_m, n=len(reg), vi=len(vi_only),
                y26=any(b.year == "2026" for b in reg))

def freq_label(st):
    k = len(st["yrs"])
    if k >= 4 or (k >= 3 and st["sqp"]): return "very often"
    if k >= 2 or (k >= 1 and st["sqp"]): return "often"
    if k == 1: return "once"
    if k == 0 and st["sqp"]: return "only in the SQP 2026-27"
    return "not asked in the mined papers"

# repeats: blocks in the same topic whose wording overlaps strongly
def sig(b):
    return set(norm_words(" ".join(re.sub(r"\[[^\]]*\]", " ", r["stem"]) + " " + r["options"] for r in b.rows)))
def clusters(t):
    bs = [b for b in tblocks.get(t, [])]
    parent = list(range(len(bs)))
    def f(i):
        while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
        return i
    sigs = [sig(b) for b in bs]
    for i in range(len(bs)):
        for j in range(i + 1, len(bs)):
            if bs[i].pid == bs[j].pid: continue
            a, c = sigs[i], sigs[j]
            if not a or not c: continue
            jac = len(a & c) / len(a | c)
            if jac >= 0.45 and abs(bs[i].marks - bs[j].marks) <= 3:
                parent[f(i)] = f(j)
    groups = collections.defaultdict(list)
    for i, b in enumerate(bs): groups[f(i)].append(b)
    return [g for g in groups.values() if len({b.pid for b in g}) >= 2]

def label(b):
    return f"{SHORT[b.pid]} Q{b.qn}" + ("-VI" if b.vi else "")

def first_text(b, n=150):
    s = full_question(b.rows) if all(r["part"].startswith("d") for r in b.rows) and len(b.rows) > 1 else b.rows[0]["stem"]
    s = re.sub(r"\s+", " ", s)
    return (s[:n] + "…") if len(s) > n else s

def sort_key(b):
    return (ORDER.index(b.pid), int(b.qn) if b.qn.isdigit() else 0, b.vi)

MARK_GROUPS = [("1", "1 mark · MCQ, assertion–reason, match the following"), ("2", "2 marks · very short answer"),
               ("3", "3 marks · short answer"), ("4", "4 marks · case-based / source-based (Term 2 2022: long answer)"),
               ("5", "5 marks · long answer")]

# ------------------------------------------------------------------ the BANK
NB = len([b for b in BL if not b.vi]); NV = len([b for b in BL if b.vi])
bank = []
bank += ["# Physical Education (048) · Question Bank", "",
         "**Every real board question from your mined papers, sorted by unit → topic → marks, each with its marking-scheme answer word for word.**", "",
         f"- **Rests on 11 papers:** 2022 Term 2 (main and compartment), 2023, 2024, 2025, 2026 (main and compartment each), and the CBSE Sample Paper 2026-27. That makes {NB} printed questions and {NV} visually impaired (VI) alternatives. Vault: `{VAULT_NAME}` ({len(I)} question rows, {len(S)} scheme lines, {NERR} corrections applied).",
         "- **Copied by code** from the vault with its corrections applied. Nothing is typed by hand or invented. `(sic)` marks a misprint kept as printed. Text in [square brackets] is the miners' note.",
         "- **⚠ notes** are this audit's: a scheme slip or doubtful key, with the answer to learn.",
         "- **Topics** are the official CBSE 2026-27 Class XII syllabus topics, checked against the syllabus PDF. **◇** marks the one grouping that is not a syllabus topic: asana questions whose asana sits in more than one disease list.",
         "- **Class XI content:** questions the 2026-27 syllabus places in Class XI (mostly 2022 Term 2, plus 3 in the Sample Paper 2026-27) are kept in a last section, not in the units.",
         "- **Order inside a topic:** by marks (1 → 5). Within each mark group the newest paper comes first, and the Sample Paper 2026-27 leads.",
         "- **Figures:** questions that print a picture (identify the asana, fixtures, logos) describe it in words. Practise them with the paper open.",
         "- **Not here:** 2022 Term 1 (MCQ-only) and papers before 2022, because they were not mined. 2022 Term 2 covered only half the syllabus.", "",
         "## Contents", ""]
for u, (rn, name) in UNITS_ALL.items():
    bank.append(f"- [{uname(u)}](#{anc(u)})")
    for t in topics_in_unit(u):
        st = tstats(t)
        if not tblocks.get(t): continue
        bank.append(f"  - {topic_name(t)} — {len(tblocks[t])} question{'s' if len(tblocks[t]) != 1 else ''}")
bank.append("")
for u, (rn, name) in UNITS_ALL.items():
    bank += [f'<a id="{anc(u)}"></a>', "", f"## {uname(u)}", ""]
    ub = [b for b in BL if b.unit == u]
    bank.append(f"*{len([b for b in ub if not b.vi])} questions + {len([b for b in ub if b.vi])} VI alternatives across the mined papers.*")
    bank.append("")
    for t in topics_in_unit(u):
        bs = tblocks.get(t, [])
        st = tstats(t)
        bank.append(f"### {topic_name(t)}")
        bank.append("")
        if not bs:
            bank += ["*Not asked in the mined papers (2022 T2–2026 and the SQP 2026-27).*", ""]
            continue
        yrs = ", ".join(st["yrs"]) or "none"
        bank.append(f"*Asked in {len(st['yrs'])} of 5 board years ({yrs}) · {len(st['papers'])} of 10 board papers · {fm(st['marks'])} marks in all · in SQP 2026-27: {'yes' if st['sqp'] else 'no'}.*")
        bank.append("")
        for mk, mname in MARK_GROUPS:
            g = sorted([b for b in bs if fm(b.marks) == mk], key=sort_key)
            if not g: continue
            bank += [f"**▸ {mname}**", ""]
            for b in g: bank += render_block(b)
            bank.append("---"); bank.append("")
open(os.path.join(OUT, "PE 048 Question Bank (2022-2026 + SQP 2026-27).md"), "w").write("\n".join(bank))

# ------------------------------------------------------------------ the PACK
def unit_marks(pid, u):
    return sum(b.marks for b in BL if b.pid == pid and b.unit == u and not b.vi)

pk = []
pk += ["# Physical Education (048) · Board Pack", "",
       "**The board's picture of every unit and topic, worked out from your mined papers: how often each topic comes, for how many marks, in what form, which questions repeat, and model answers in the board's own words.** The full question bank is the companion file.", "",
       "- **Based on** 10 board papers (2022 Term 2 main and compartment; 2023, 2024, 2025, 2026 main and compartment) and the CBSE Sample Paper 2026-27. Each count states its base: *k of 5 board years*, *papers of 10*.",
       "- **Marks** count the marks printed on the paper, before the *attempt any* choice. A 2023–26 paper prints 80 marks of questions for a 70-mark exam: Section B any 5 of 6, Section C any 5 of 6, Section E any 3 of 4. VI alternatives are never counted.",
       "- **“How often”** is evidence: *very often* means asked in 4–5 of 5 board years, or 3 years plus the SQP. *often* means 2–3 years, or in the SQP. It is a frequency, **never a promise**. The 2027 paper can ask anything in the syllabus.",
       "- **Topics** are the official CBSE 2026-27 Class XII syllabus topics (checked against the syllabus PDF). **◇** marks the one grouping that is not a syllabus topic. **⚠** marks an audit note.", "",
       "## 1 · The paper (2023–2026 board papers and SQP 2026-27, all the same)", "",
       "| Section | Questions | Marks each | Type | Choice |", "|---|---|---|---|---|",
       "| A | 1–18 | 1 | MCQ, assertion–reason, match the following, identify the asana | all compulsory |",
       "| B | 19–24 | 2 | very short answer | attempt any 5 |",
       "| C | 25–30 | 3 | short answer | attempt any 5 |",
       "| D | 31–33 | 4 | case-based / source-based (often a fixture, a logo, a picture) | internal choice inside one part |",
       "| E | 34–37 | 5 | long answer | attempt any 3 |", "",
       "*3 hours, 70 marks. 2022 Term 2 was a 35-mark half-syllabus paper: A 9×2 (any 7), B 5×3 (any 3), C 4×4 (any 3).*", "",
       "## 2 · Unit weight in the papers", "",
       "| Unit | Syllabus 2026-27 | " + " | ".join(SHORT[p] for p in ORDER if p.startswith("20") or p.startswith("SQP")) + " | avg 2023–26 |",
       "|---|---|" + "---|" * (len([p for p in ORDER if not p.startswith("T2")]) + 1)]
P8 = ["2026-75", "2026C-757", "2025-75", "2025C-75S", "2024-75", "2024C-75S", "2023-75", "2023C-75"]
for u, (rn, name) in UNITS.items():
    cells = [fm(unit_marks(p, u)) for p in ORDER if not p.startswith("T2")]
    avg = sum(unit_marks(p, u) for p in P8) / 8
    pk.append(f"| {rn} · {name.split(' (')[0]} | **{official_weight(u)}** | " + " | ".join(cells) + f" | **{avg:.1f}** |")
cells = [fm(unit_marks(p, "X11")) for p in ORDER if not p.startswith("T2")]
pk.append("| Class XI content | — | " + " | ".join(cells) + f" | {sum(unit_marks(p, 'X11') for p in P8) / 8:.1f} |")
pk += ["", "*Paper columns: marks printed per unit, out of 80 printed per paper. **Syllabus 2026-27** is CBSE's own weight for the unit (official syllabus PDF, p. 13); where it prints a b* part, that part is a concept-based question (tactile diagram, data interpretation or case) that visually impaired candidates answer instead, and the weights add up to the paper's 80 printed marks.*", ""]

# most asked topics
allt = [t for u in UNITS for t in topics_in_unit(u) if tblocks.get(t)]
rank = sorted(allt, key=lambda t: (-len(tstats(t)["yrs"]), -tstats(t)["marks"]))
pk += ["## 3 · Most-asked topics (all units)", "", "| # | Unit | Topic | Board years (of 5) | Papers (of 10) | Marks in all | SQP 26-27 |", "|---|---|---|---|---|---|---|"]
for i, t in enumerate(rank[:20], 1):
    st = tstats(t); u = PTOP[t][0] if t in PTOP else SY[t]["chapter"]
    pk.append(f"| {i} | {UNITS[u][0]} | {topic_name(t)} | {len(st['yrs'])} ({', '.join(st['yrs'])}) | {len(st['papers'])} | {fm(st['marks'])} | {'✓' if st['sqp'] else ''} |")
pk.append("")
never = [t for u in UNITS for t in topics_in_unit(u) if not tblocks.get(t)]
pk += ["**Not asked in any mined paper:** " + ("; ".join(f"{topic_name(t)} (Unit {UNITS[SY[t]['chapter']][0]})" for t in never if t in SY) if never else "every listed topic has been asked at least once.") + " A topic not asked so far is not a topic that won't come.", ""]

# calculation toolkit
pk += ["## 4 · Calculation toolkit (every formula the mined papers and schemes used)", "",
       "*Layout by the builder; each formula is one the miners recorded from a printed question or scheme (vault table FORMULAE). Fixtures are computed every year: learn these cold.*", "",
       "| What | Formula | Asked in |", "|---|---|---|",
       "| Matches, knock-out | N − 1 | 2023 M Q13 · 2023 C Q13, Q34 · 2024 M Q33 · SQP Q31 |",
       "| Byes | NB = (next power of 2) − N | 2023 C Q34 · 2024 M Q33 · 2025 M Q31 · SQP Q31 |",
       "| Teams in each half (N odd) | upper (N + 1)/2 · lower (N − 1)/2 | 2023 C Q34 |",
       "| Byes in each half (NB odd) | lower (NB + 1)/2 · upper (NB − 1)/2 | 2025 M Q31 · 2025 C Q2, Q31 · SQP Q31 |",
       "| Rounds, knock-out | n, where 2ⁿ is the power of 2 equal to or next above N | 2023 C Q34 · 2024 M Q33 |",
       "| Non-bye teams | N − NB | 2025 M Q31 |",
       "| Matches, single league (round robin) | N(N − 1)/2 | 2023 M Q31 · 2024 C Q31 · 2025 C Q31 · 2026 M Q31 |",
       "| Matches, double league | N(N − 1) | SQP Q31 |",
       "| Rounds, single league | N − 1 if N even · N if N odd | 2024 C Q31 · 2026 M Q31 |",
       "| Harvard step test, fitness index (short form) | (100 × duration of exercise in s) / (5.5 × pulse count from 1 to 1.5 min) | 2024 M Q25 · 2026 C Q24 (formula and norms: 2025 M Q22) |",
       "| BMI | weight (kg) / height (m)² · healthy range 18.5–24.9 | 2023 M Q23 · 2024 M Q15 |", "",
       "Worked by the schemes: 7 teams in a league give 21 matches; 19 teams in a knock-out give 18 matches and 13 byes (7 lower, 6 upper); 58 teams give 6 byes; Harvard 275 s with pulse count 100 gives an index of 50; 80 s with 70 gives about 20.78; 72 kg at 1.68 m gives a BMI of 25.51.", ""]

# audit list
def iid_label(iid):
    for pid in sorted(PAPER_NAME, key=len, reverse=True):
        if iid.startswith(pid + "-"):
            return f"{PAPER_NAME[pid]} · {iid[len(pid) + 1:]}"
    return iid
pk += ["## 5 · Scheme slips and doubtful keys (learn the corrected answer)", ""]
for iid, note in AUDIT.items():
    if note.startswith("◇"): continue
    pk.append(f"- **{iid_label(iid)}** — {note}")
pk.append("")

pk += ["## 6 · Unit by unit", ""]
for u, (rn, name) in UNITS_ALL.items():
    ub = [b for b in BL if b.unit == u and not b.vi]
    avg = sum(unit_marks(p, u) for p in P8) / 8
    pk += [f"### {uname(u)}", "",
           (f"*{len(ub)} questions in the mined papers · about {avg:.1f} printed marks per 2023–26 paper · syllabus weight {official_weight(u)}.*" if u != "X11" else
            f"*{len(ub)} questions in the mined papers that the 2026-27 syllabus places in Class XI. {len([b for b in ub if b.pid != 'SQP2627-048'])} are 2022 Term 2; the Sample Paper 2026-27 asks {len([b for b in ub if b.pid == 'SQP2627-048'])} of them, so learn their one-line definitions too. One more half-question, 2022 T2 C Q17 (endomorph, mesomorph), is Class XI content and is listed under Personality.*"), "",
           "| Topic | How often | Years | Marks in all | By marks (1/2/3/4/5) | SQP 26-27 |", "|---|---|---|---|---|---|"]
    for t in topics_in_unit(u):
        st = tstats(t)
        bym = "/".join(str(st["by_m"].get(m, 0)) for m in ["1", "2", "3", "4", "5"])
        pk.append(f"| {topic_name(t)} | {freq_label(st)} | {', '.join(st['yrs']) or '—'} | {fm(st['marks'])} | {bym} | {'✓ ' + ', '.join('Q' + b.qn for b in st['sqp']) if st['sqp'] else '—'} |")
    pk.append("")
    for t in topics_in_unit(u):
        bs = tblocks.get(t, [])
        if not bs: continue
        st = tstats(t)
        pk += [f"#### {topic_name(t)}", ""]
        pk.append(f"- **How often:** {freq_label(st)}: {len(st['yrs'])} of 5 board years ({', '.join(st['yrs']) or '—'}), {len(st['papers'])} of 10 papers, {fm(st['marks'])} marks in all" + (f"; also in SQP 2026-27 ({', '.join('Q' + b.qn + ' · ' + fm(b.marks) + ' m' for b in st['sqp'])})" if st['sqp'] else "") + ".")
        forms = collections.Counter()
        for b in bs:
            if b.vi: continue
            forms[fm(b.marks) + "-mark"] += 1
        pk.append("- **Forms:** " + ", ".join(f"{v}× {k}" for k, v in sorted(forms.items())) + ".")
        cl = clusters(t)
        if cl:
            pk.append("- **Asked again** (same or very similar wording; check each in the Bank):")
            for g in sorted(cl, key=lambda g: -len(g)):
                g = sorted(g, key=sort_key)
                pk.append(f"  - {' · '.join(label(b) for b in g)}: “{first_text(g[0], 130)}”")
        # the questions, newest first, one line each
        pk.append("- **Every asking:** " + "; ".join(f"{label(b)} ({fm(b.marks)}m)" for b in sorted(bs, key=sort_key)) + ".")
        traps = [AUDIT[r["instance_id"]] for b in bs for r in b.rows if r["instance_id"] in AUDIT and not AUDIT[r["instance_id"]].startswith("◇")]
        for tr in traps: pk.append(f"- {tr}")
        # model answer: highest marks, newest board paper (main before compartment), with scheme lines, no audit flag
        cands = [b for b in bs if not b.vi and sum(len(sa[r['instance_id']]) for r in b.rows) > 0
                 and not any(r['instance_id'] in AUDIT for r in b.rows)]
        if cands:
            best = sorted(cands, key=lambda b: (-b.marks, b.pid == "SQP2627-048", ORDER.index(b.pid)))[0]
            pk.append(f"- **Model answer** (the board's own scheme lines):")
            pk.append("")
            pk += ["  " + x if x else "" for x in render_block(best, label_level="#####")]
        pk.append("")
pk += ["## 7 · How this Pack was built", "",
       f"Built by code (`build_pe_pack.py`) from the vault `{VAULT_NAME}` with its {NERR} corrections applied. Topics follow the official 2026-27 syllabus, which the vault now carries as VERIFIED. Counts are computed over printed questions; OR sides count once; VI alternatives are never counted; a case-based or multi-part question counts toward the topic most of its parts belong to. Repeats are found by word overlap inside a topic, so check a listed repeat against the Bank before relying on it. The full audit of the mining is in `PE 048 Mining Audit.md`.", ""]
open(os.path.join(OUT, "PE 048 Board Pack (2022-2026 + SQP 2026-27).md"), "w").write("\n".join(pk))
print("blocks", len(BL), "bank KB", round(len("\n".join(bank).encode()) / 1024), "pack KB", round(len("\n".join(pk).encode()) / 1024))
