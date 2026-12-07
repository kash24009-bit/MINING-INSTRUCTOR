#!/usr/bin/env python3
"""mi.py - the Mining Instructor's helper (MI-02, MI-03 §7, MI-06). Standard library only.

Commands
  boot                                   fetch every branch of this repository, carry the newest saved state
                                         (instructor/SAVED.txt) into this session's branch, print the open PROGRESS lines
  vaults [--subjects PHY,MAT,CHE]        load each subject's newest vault, read only, into work/vaults/<SUB>/
  table SUB REL [--where col=val ...] [--cols a,b,c] [--count]
                                         read a vault table with its ERRATA corrections applied (the vault's own kit)
  spec "<her format>" [--subject S]      read a custom-test format: slots, questions, marks, minutes (computed)
  save "<message>" [--tick TEXT] [--open TEXT] [--no-push]
                                         tick a PROGRESS line, stamp SAVED.txt, commit everything outside work/, push

Edition 2026-12-04 (first edition; tested on the Maths vault B00 and the Physics vault B12).
"""
import argparse, csv, datetime as dt, hashlib, importlib.util, io, json, os, re, subprocess, sys
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, "work")
OWNER = "kash24009-bit"
SUBJECTS = {  # subject -> (mining repository, vault prefix, name, minutes per mark: INSTRUCTOR.md §6.3)
    "PHY": ("pyq-physics-minning-instructions-updated", "PHY-VAULT", "Physics (042)", Fraction(5, 2)),
    "MAT": ("MATHS-MINING-INSTRUCTIONS", "MAT-VAULT", "Maths (041)", Fraction(9, 4)),
    "CHE": ("CHEMISTRY-MINING-INSTRUCTIONS", "CHE-VAULT", "Chemistry (043)", Fraction(5, 2)),
}
ALIASES = {"physics": "PHY", "phy": "PHY", "maths": "MAT", "math": "MAT", "mathematics": "MAT", "mat": "MAT",
           "chemistry": "CHE", "chem": "CHE", "che": "CHE"}
CARRY = ("instructor", "papers", "packs", "analysis", "figures")
PROGRESS = os.path.join(ROOT, "instructor", "PROGRESS.md")
SAVED = os.path.join(ROOT, "instructor", "SAVED.txt")


def sh(args, cwd=ROOT, check=True, quiet=False):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit(f"FAILED: {' '.join(args)}\n{r.stderr.strip()[-800:]}")
    return r


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def subject(s):
    k = ALIASES.get(s.strip().lower(), s.strip().upper())
    if k not in SUBJECTS:
        raise SystemExit(f"REFUSED: unknown subject {s!r}; use PHY, MAT or CHE")
    return k


# ------------------------------------------------------------------------------------------------ vaults (MI-02)
VAULT_RE = r"^outputs/vault/{pfx}-B(\d+)-(\d{{8}}-\d{{4}})-(\d+)r\.json$"


def mirror(sub):
    repo = SUBJECTS[sub][0]
    m = os.path.join(WORK, "mirrors", sub + ".git")
    url = f"https://github.com/{OWNER}/{repo}"
    if not os.path.isdir(m):
        os.makedirs(m)
        sh(["git", "init", "-q", "--bare", m])
        sh(["git", "-C", m, "remote", "add", "origin", url])
    r = sh(["git", "-C", m, "fetch", "-q", "--depth=1", "--filter=blob:none", "origin", "+refs/heads/*:refs/heads/*"], check=False)
    if r.returncode != 0:  # no partial clone through this proxy: fetch the trees and blobs
        sh(["git", "-C", m, "fetch", "-q", "--depth=1", "origin", "+refs/heads/*:refs/heads/*"])
    return m


def newest_vault(sub, m):
    pat = re.compile(VAULT_RE.format(pfx=SUBJECTS[sub][1]))
    best = None
    for ref in sh(["git", "-C", m, "for-each-ref", "--format=%(refname:short)", "refs/heads"]).stdout.split():
        for path in sh(["git", "-C", m, "ls-tree", "-r", "--name-only", ref, "outputs/vault"], check=False).stdout.split("\n"):
            g = pat.match(path.strip())
            if g:
                key = (int(g.group(1)), g.group(2), int(g.group(3)))
                if best is None or key > best[0]:
                    best = (key, ref, path.strip())
    return best


def unpack(sub, m, ref, path):
    raw = sh(["git", "-C", m, "cat-file", "-p", f"{ref}:{path}"]).stdout
    d = json.loads(raw)
    if d.get("kind") != "pyqkit-vault":
        raise SystemExit(f"REFUSED: {path} is not a pyqkit vault")
    v = os.path.join(WORK, "vaults", sub)
    if os.path.isdir(v):
        sh(["rm", "-rf", v])
    bad = []
    for rel, c in d["files"].items():
        text = c["text"] if isinstance(c, dict) else c
        if isinstance(c, dict) and c.get("sha256") and hashlib.sha256(text.encode("utf-8")).hexdigest() != c["sha256"]:
            bad.append(rel)
        p = os.path.join(v, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    sha = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    with open(os.path.join(v, "SOURCE.txt"), "w", encoding="utf-8") as f:
        f.write(f"repository: {OWNER}/{SUBJECTS[sub][0]}\nbranch: {ref}\nfile: {path}\nsha256: {sha}\nloaded: {now()}\n"
                f"kit_edition: {d.get('kit_edition', '')}\nstate: {json.dumps(d.get('state', {}))}\n")
    if bad:
        raise SystemExit(f"REFUSED: sha256 mismatch in {sub} vault files {bad}: do not use this vault; tell her in one line")
    return v, d.get("state", {})


_KITS = {}


def kit(sub):
    v = os.path.join(WORK, "vaults", sub)
    if sub not in _KITS:
        p = os.path.join(v, "tools", "pyqkit.py")
        k = None
        if os.path.exists(p):
            spec = importlib.util.spec_from_file_location(f"pyqkit_{sub}", p)
            k = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(k)
        _KITS[sub] = k
    return v, _KITS[sub]


def load_table(sub, rel):
    """A vault table as the miner's own reports read it: ERRATA corrections applied (MI-02 §3)."""
    sub = subject(sub)
    v, k = kit(sub)
    if not os.path.exists(os.path.join(v, rel)):
        return []
    if k is not None and hasattr(k, "table"):
        return [dict(r) for r in k.table(v, rel, errata=(rel != "l1/ERRATA.csv"))]
    print(f"WARNING: no kit in the {sub} vault; {rel} read raw, corrections NOT applied", file=sys.stderr)
    with open(os.path.join(v, rel), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cmd_vaults(a):
    subs = [subject(s) for s in a.subjects.split(",")] if a.subjects else list(SUBJECTS)
    for sub in subs:
        try:
            m = mirror(sub)
        except SystemExit as e:
            print(f"{sub}: repository not reachable ({str(e).splitlines()[0]}); attach {OWNER}/{SUBJECTS[sub][0]} and retry")
            continue
        best = newest_vault(sub, m)
        if not best:
            print(f"{sub} {SUBJECTS[sub][2]}: no vault on any branch yet (nothing mined)")
            continue
        (batch, stamp, rows), ref, path = best
        v, state = unpack(sub, m, ref, path)
        inst = load_table(sub, "l1/INSTANCES.csv")
        papers = sorted({(r["year"], r["exam"], r["paper_id"]) for r in inst})
        years = sorted({(r["year"], r["exam"]) for r in inst})
        steps = load_table(sub, "l1/STEP-AWARDS.csv")
        print(f"{sub} {SUBJECTS[sub][2]}: batch {batch}, {os.path.basename(path)} on {ref}; "
              f"{len(inst)} question rows, {len(steps)} scheme lines, {len(papers)} papers; "
              f"years closed: {', '.join(map(str, state.get('years_closed', []))) or 'none'}")
        by = {}
        for y, e in years:
            by.setdefault(y, []).append(e)
        print("   years and exams: " + "; ".join(f"{y} {'/'.join(sorted(es))}" for y, es in sorted(by.items())))


def cmd_table(a):
    rows = load_table(a.sub, a.rel)
    for w in a.where:
        k, _, val = w.partition("=")
        rows = [r for r in rows if r.get(k, "") == val]
    if a.count:
        print(len(rows))
        return
    cols = a.cols.split(",") if a.cols else (list(rows[0].keys()) if rows else [])
    out = csv.writer(sys.stdout)
    out.writerow(cols)
    for r in rows:
        out.writerow([r.get(c, "") for c in cols])


# ------------------------------------------------------------------------------------------------ spec (MI-03 §7)
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}
KIND = {1: "1-mark (MCQ / AR / VSA)", 2: "2-mark", 3: "3-mark", 4: "4-mark case-based", 5: "5-mark", 6: "6-mark"}


def parse_spec(text):
    t = text.lower().replace("×", "x").replace("–", "-").replace("—", "-")
    total = None
    for p in (r"(?:test|paper|sheet)\s*(?:of|:|-)?\s*(\d+)\s*-?\s*marks?\b", r"total\s*(?:of\s*)?(\d+)\s*marks?\b",
              r"worth\s*(\d+)\s*marks?\b", r"^\s*(\d+)\s*-?\s*marks?\b", r"(\d+)\s*-?\s*marks?\s+(?:test|paper|sheet)\b"):
        g = re.search(p, t)
        if g:
            total = int(g.group(1))
            t = t[:g.start()] + " " + t[g.end():]
            break
    slots, rest = [], t
    pats = [
        (r"(\d+)\s*(?:mcqs?|multiple[- ]choice(?: questions?)?)", lambda m: (int(m.group(1)), 1, "MCQ")),
        (r"(\d+)\s*(?:a-?r|assertion[- ]reason)(?: questions?|s)?\b", lambda m: (int(m.group(1)), 1, "assertion-reason")),
        (r"(\d+)\s*case(?:[- ]based| stud(?:y|ies)|s)?(?: questions?)?(?:\s*(?:of\s*)?(\d)\s*marks?)?",
         lambda m: (int(m.group(1)), int(m.group(2) or 4), "case-based")),
        (r"(\d+)\s*x\s*(\d+)(?:\s*marks?)?", lambda m: (int(m.group(1)), int(m.group(2)), None)),
        (r"(\d+)\s*(one|two|three|four|five|six)[- ]?marks?(?:er)?s?(?: questions?)?",
         lambda m: (int(m.group(1)), WORDS[m.group(2)], None)),
        (r"(\d+)\s+(\d)\s*-\s*marks?(?:er)?s?(?: questions?)?|(\d+)\s+(\d)\s+marks?(?:er)?s?(?: questions?)?",
         lambda m: (int(m.group(1) or m.group(3)), int(m.group(2) or m.group(4)), None)),
        (r"(\d+)\s*(?:questions?\s*)?of\s*(\d)\s*marks?(?: each)?", lambda m: (int(m.group(1)), int(m.group(2)), None)),
    ]
    for p, f in pats:
        for m in list(re.finditer(p, rest)):
            n, mk, kind = f(m)
            slots.append({"count": n, "marks": mk, "kind": kind or KIND.get(mk, f"{mk}-mark")})
        rest = re.sub(p, " ", rest)
    left = re.sub(r"[\s,;:+.&·()\-]|\band\b|\bwith\b|marks?|questions?|\btest\b|\bpaper\b|\bsheet\b|\ba\b|\bof\b|\bmake\b|\bme\b|\beach\b", "", rest)
    return slots, total, left


def cmd_spec(a):
    slots, total, left = parse_spec(a.text)
    if not slots:
        raise SystemExit("REFUSED: no part of the format could be read; ask her once for it as e.g. '10 MCQ, 2x5, 5x2'")
    per = SUBJECTS[subject(a.subject)][3] if a.subject else Fraction(5, 2)
    q = sum(s["count"] for s in slots)
    mk = sum(s["count"] * s["marks"] for s in slots)
    order = sorted(slots, key=lambda s: (s["marks"], s["kind"] != "MCQ"))
    for s in order:
        print(f"  {s['count']:>3} x {s['marks']} mark  {s['kind']:<26} = {s['count'] * s['marks']:>3} marks")
    mins = per * mk
    print(f"questions {q} | marks {mk} | minutes {float(mins):g} (at {float(per):g} a mark"
          + (f", {SUBJECTS[subject(a.subject)][2]})" if a.subject else ", subject not given)"))
    if total is not None and total != mk:
        print(f"MISMATCH: she said {total} marks; the parts add to {mk}. Ask her once, showing both numbers.")
    elif total is not None:
        print(f"MATCH: her total {total} = the parts")
    if left.strip():
        print(f"UNREAD: '{left.strip()}' - ask her once what it means")


# ------------------------------------------------------------------------------------------------ boot and save (MI-06)
def stamp_of(ref):
    r = sh(["git", "show", f"{ref}:instructor/SAVED.txt"], check=False)
    return r.stdout.split("\n", 1)[0].strip() if r.returncode == 0 else ""


def cmd_boot(a):
    sh(["git", "fetch", "-q", "--depth=1", "origin", "+refs/heads/*:refs/remotes/origin/*"], check=False)
    here = stamp_of("HEAD")
    best = ("", "")
    for ref in sh(["git", "for-each-ref", "--format=%(refname:short)", "refs/remotes/origin"]).stdout.split():
        s = stamp_of(ref)
        if s > best[0]:
            best = (s, ref)
    if best[0] > here:
        moved = []
        for d in CARRY:
            if sh(["git", "cat-file", "-e", f"{best[1]}:{d}"], check=False).returncode == 0:
                sh(["git", "checkout", best[1], "--", d])
                moved.append(d)
        sh(["git", "add", "-A", "--", "."])  # work/ is in .gitignore (L-14)
        sh(["git", "commit", "-q", "-m", f"MI | carry forward from {best[1]} (saved {best[0]})"], check=False)
        print(f"BOOT: carried forward {', '.join(moved)} from {best[1]} (saved {best[0]}); this branch had {here or 'nothing saved'}")
    else:
        print(f"BOOT: this branch holds the newest saved state ({here or 'none yet'})")
    if os.path.exists(PROGRESS):
        lines = [ln for ln in open(PROGRESS, encoding="utf-8").read().split("\n") if ln.startswith("- [ ]")]
        print(f"open PROGRESS lines: {len(lines)}")
        for ln in lines:
            print("  " + ln)
    les = os.path.join(ROOT, "instructor", "LESSONS.md")
    if os.path.exists(les):
        print(f"LESSONS: {len(re.findall(r'^- \*\*L-', open(les, encoding='utf-8').read(), re.M))} entries (read them all)")


def tick(text, note):
    lines = open(PROGRESS, encoding="utf-8").read().split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith("- [ ]") and text in ln:
            lines[i] = "- [x]" + ln[5:] + f" (saved {note})"
            open(PROGRESS, "w", encoding="utf-8").write("\n".join(lines))
            return True
    return False


def add_open(text):
    lines = open(PROGRESS, encoding="utf-8").read().rstrip("\n").split("\n")
    lines.append(f"- [ ] {text}")
    open(PROGRESS, "w", encoding="utf-8").write("\n".join(lines) + "\n")


def latest_index(branch):
    pdir = os.path.join(ROOT, "papers")
    days = sorted(d for d in os.listdir(pdir) if re.match(r"\d{4}-\d{2}-\d{2}$", d)) if os.path.isdir(pdir) else []
    if not days:
        return None
    day = days[-1]
    out = [f"# Newest papers · {day}", "*Rewritten by tools/mi.py save at every delivery. Links point to the branch that saved them.*", ""]
    for f in sorted(os.listdir(os.path.join(pdir, day))):
        rel = f"papers/{day}/{f}"
        out.append(f"- [{f}](https://github.com/{OWNER}/MINING-INSTRUCTOR/blob/{branch}/{rel.replace(' ', '%20')})")
    open(os.path.join(pdir, "LATEST.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    return day


def cmd_save(a):
    stamp = now()
    if a.tick and not tick(a.tick, stamp):
        raise SystemExit(f"REFUSED: no open PROGRESS line contains {a.tick!r}; nothing saved")
    if a.open:
        add_open(a.open)
    with open(SAVED, "w", encoding="utf-8") as f:
        f.write(f"{stamp}\n{a.message}\n")
    branch = sh(["git", "rev-parse", "--abbrev-ref", "HEAD"]).stdout.strip()
    latest_index(branch)
    sh(["git", "add", "-A", "--", "."])  # work/ is in .gitignore; an explicit :!work pathspec fails once work/ exists (L-14)
    changed = [c for c in sh(["git", "diff", "--cached", "--name-only", "-z"]).stdout.split("\0") if c]  # names may hold spaces
    sh(["git", "commit", "-q", "-m", f"MI | {a.message}"])
    pushed = "not pushed (--no-push)"
    if not a.no_push:
        for _ in range(2):
            r = sh(["git", "push", "-q", "-u", "origin", "HEAD"], check=False)
            if r.returncode == 0:
                pushed = "pushed"
                break
        else:
            pushed = "PUSH FAILED: run `python3 tools/mi.py save` again before ending the turn"
    print(f"SAVED {stamp} | {a.message} | {len(changed)} file(s) | branch {branch} | {pushed}")
    for c in changed:
        if c.startswith(("papers/", "packs/", "instructor/predictions/", "analysis/")) and not c.endswith(".csv"):
            print(f"  https://github.com/{OWNER}/MINING-INSTRUCTOR/blob/{branch}/{c.replace(' ', '%20')}")


def main():
    ap = argparse.ArgumentParser(prog="mi.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("boot"); s.set_defaults(fn=cmd_boot)
    s = sp.add_parser("vaults"); s.add_argument("--subjects", default=""); s.set_defaults(fn=cmd_vaults)
    s = sp.add_parser("table"); s.add_argument("sub"); s.add_argument("rel")
    s.add_argument("--where", action="append", default=[]); s.add_argument("--cols", default="")
    s.add_argument("--count", action="store_true"); s.set_defaults(fn=cmd_table)
    s = sp.add_parser("spec"); s.add_argument("text"); s.add_argument("--subject", default=""); s.set_defaults(fn=cmd_spec)
    s = sp.add_parser("save"); s.add_argument("message"); s.add_argument("--tick", default="")
    s.add_argument("--open", default=""); s.add_argument("--no-push", dest="no_push", action="store_true")
    s.set_defaults(fn=cmd_save)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
