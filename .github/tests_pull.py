"""Builds the Monthly tests page. Takes numbers only, from auto/results/ in the public lab repo; the page is made here.
python3 tests_pull.py <bare clone of richmond-towers-lab> <tests folder of the site>"""
import json, math, re, shutil, subprocess, sys
from pathlib import Path
import journal_pages as pages
OWNER = "https://github.com/thoughtfulsavages/richmond-towers-lab"; SITE = "https://towers.jqfreeman.com/tests/"
WORDS = re.compile(r"[A-Za-z0-9 ,.:;'()?/%-]{1,200}", re.A); MONTH = re.compile(r"20\d\d-(0[1-9]|1[0-2])", re.A); NAMES = "January February March April May June July August September October November December".split()
LEAD = "Code runs these tests on the 2nd of each month and posts the numbers as they land, good or bad. No AI writes or judges them."
LIMITS = ("Ranges are 95% ranges. They cover the luck of the draw, not every way a test can be wrong.", "The fraud-filter and loan tests use the same public data each month, so they check that our result holds, not that the world changed.",
          "The email test uses small open models only. Large commercial models may behave differently.", "The wallet test reads public chain records. It cannot tell which operations an AI agent sent.")
class Refused(Exception): pass
def need(ok, why):
    if not ok: raise Refused(why)
def words(v, what): need(isinstance(v, str) and WORDS.fullmatch(v), "odd text in " + what); return v
def title(month): return f"{NAMES[int(month[5:]) - 1]} {month[:4]}"
def read(repo):
    def git(*a): return subprocess.run(["git", "-C", str(repo), *a], check=True, stdout=subprocess.PIPE, timeout=60).stdout
    out = {}; listed = [r for r in git("ls-tree", "-z", "--long", "HEAD", "auto/results/").split(b"\0") if r]; need(len(listed) <= 600, "too many files")
    for line in listed:
        meta, name = line.decode("ascii").split("\t", 1); mode, _, oid, size = meta.split(); name = name.removeprefix("auto/results/")
        need(mode == "100644" and name.endswith(".json") and MONTH.fullmatch(name[:-5]) and int(size) <= 200_000, "unexpected file: " + name[:80]); out[name[:-5]] = check(name[:-5], json.loads(git("cat-file", "blob", oid)))
    return dict(sorted(out.items(), reverse=True))
def check(month, d):
    """Keep only what the page uses, and only if it has the right shape."""
    need(isinstance(d, dict) and d.get("month") == month and isinstance(d.get("tests"), list) and len(d["tests"]) <= 60 and re.fullmatch(r"20\d\d-\d\d-\d\dT\d\d:\d\d:\d\d\+00:00", str(d.get("made")), re.A), month); o = {"month": month, "made": d["made"], "tests": []}
    for t in d["tests"]:
        need(re.fullmatch(r"E\d{1,3}", str(t.get("id")), re.A) and t.get("state") in ("ran", "did not run") and re.fullmatch(r"studies/E[\w-]{1,80}/PREREG\.md", str(t.get("plan")), re.A) and len(t["numbers"]) <= 40, "test"); k = {"id": t["id"], **{w: words(t.get(w), w) for w in ("title", "question", "fresh")}, "state": t["state"], "plan": f"{OWNER}/blob/main/{t['plan']}", "numbers": []}
        if t["state"] == "ran": need(t["numbers"] and re.fullmatch(re.escape(OWNER) + r"/actions/runs/\d{6,15}", str(t.get("run")), re.A), "run address"); k["run"] = t["run"]
        for n in t["numbers"]:
            v = {"label": words(n.get("label"), "label"), "unit": n.get("unit")}; need(v["unit"] in ("%", "points"), "unit")
            for w in ("value", "low", "high"):
                if w in n: need(type(n[w]) in (int, float) and math.isfinite(n[w]) and abs(n[w]) <= 100, "number"); v[w] = n[w]
            for w in ("yes", "of", "runs"):
                if w in n: need(type(n[w]) is int and 0 <= n[w] < 10**9, "count"); v[w] = n[w]
            need("value" in v, "value"); k["numbers"].append(v)
        o["tests"].append(k)
    return o
def plain(x): return f"{x or 0:g}"   # never "-0"
def show(n): return f"{plain(n['value'])}%" if n["unit"] == "%" else ("+" if n["value"] > 0 else "") + plain(n["value"]) + " points"
def span(n): return f"{plain(n['low'])} to {plain(n['high'])}" if "low" in n else "not worked out"
def many(n): return f"{n['yes']:,} of {n['of']:,}" if "of" in n else f"{n['runs']} runs"
def shell(body):
    s = pages.page("tests", "Monthly tests", "@@BODY@@", LEAD)
    for old, new in ((r'<nav class="wrap journal-tabs".*?</nav>\n', ""), (r'<link rel="alternate"[^>]*>\n', ""), (r'<a href="\.\./tests/index\.html">Tests</a>', '<a href="index.html" aria-current="page">Tests</a>'), (r'<a href="index\.html" aria-current="page">Journal</a>', '<a href="../journal/index.html">Journal</a>'),
                     (r'<a href="atom\.xml">Atom feed</a>', '<a href="index.md">Plain text</a>'), (r'<a href="verify\.html">Check the log</a>', f'<a href="{OWNER}/tree/main/auto"{pages.OUT}>Code and plans</a>'), (r"Written by code from public records\. No person reviews a note before it appears\. Data may be late or incomplete\.", "Run and written by code. No person reviews a number before it appears."), (r"— Richmond Towers Journal</title>", "— Richmond Towers</title>")):
        s, n = re.subn(old, lambda _: new, s, flags=re.S); need(n == 1, "page shell changed: " + old)
    return s.replace("@@BODY@@", body)
def build(months):
    e = pages.e; latest = next(iter(months.values()), None); parts, md = [], ["# Monthly tests", "", LEAD, "", f"All numbers: {SITE}index.json", ""]
    if latest:
        earlier = list(months.values())[1:]; past = {(t["id"], n["label"]): n for m in reversed(earlier[:1]) for t in m["tests"] for n in t["numbers"]}; md += [f"Latest month: {title(latest['month'])}", ""]
        for t in latest["tests"]:
            md += [f"## {t['title']}", "", t["question"], ""]; links = f'<p class="note-meta">{e(t["fresh"])} {pages.outside(t["plan"], "The plan")}' + (f' · {pages.outside(t["run"], "The run")}' if "run" in t else "") + "</p>"; head = f'<h2>{e(t["title"])}</h2><p class="lead">{e(t["question"])}</p>'
            if t["state"] != "ran": parts.append(f'<article class="note-card">{head}<p><strong>Did not run this month.</strong></p>{links}</article>'); md += ["Did not run this month.", ""]; continue
            cols = ["What we count", title(latest["month"]), "Range", "Count"] + (["Month before"] if earlier else []); rows = [[n["label"], show(n), span(n), many(n)] + ([show(past[t["id"], n["label"]]) if (t["id"], n["label"]) in past else "new"] if earlier else []) for n in t["numbers"]]
            table = pages.table(t["title"], cols, rows).split("</h2>", 1)[1]; parts.append(f'<article class="note-card">{head}{table}{links}</article>'); md += ["| " + " | ".join(cols) + " |", "|" + " --- |" * len(cols), *("| " + " | ".join(r) + " |" for r in rows), "", f"Plan: {t['plan']}", f"Run: {t['run']}", ""]
    limits = "".join(f"<li>{e(x)}</li>" for x in LIMITS); md += ["## Limits", "", *("- " + x for x in LIMITS), ""]
    body = f'<section class="page-head journal-head"><div class="wrap"><p class="kicker">Monthly tests</p><h1>Tests that repeat every month</h1><p class="lead">{e(LEAD)}</p></div></section><section class="section" aria-label="Results"><div class="wrap note-body">' + (f'<p class="note-meta">{title(latest["month"])} · updated {pages.minute(latest["made"])} UTC</p>' if latest else "<p>The first results are on their way.</p>") + f'<div class="note-list">{"".join(parts)}</div><h2 class="table-title">Limits</h2><ul>{limits}</ul></div></section>'
    return {"index.html": shell(body), "index.md": "\n".join(md), "index.json": json.dumps({"about": LEAD, "limits": LIMITS, "months": list(months.values())}, indent=1) + "\n"}
if __name__ == "__main__":
    try:
        files = build(read(sys.argv[1])); target = Path(sys.argv[2]); need(not target.is_symlink(), "tests folder is a link"); shutil.rmtree(target, ignore_errors=True); target.mkdir()
        for name, text in files.items(): (target / name).write_text(text, encoding="utf-8")
        print("Built", ", ".join(files))
    except Refused as why: raise SystemExit("Refused: " + str(why))
