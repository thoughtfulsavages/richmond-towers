"""Build every journal page from checked records. This runs on the website's side: the publisher sends data, never pages.
The notes' own wording is in journal_topics.py. Anything that came from a record is escaped before it reaches a page."""
import hashlib
import json
from html import escape
from journal_topics import ADVICE, LABEL, METHOD, NOTICE, ORDER, REFS, RULE, long_date, short_date

BASE = "https://towers.jqfreeman.com/journal/"
NAME = "Richmond Towers Journal"
ABOUT = ("Code reads public security records three times a day and writes a short note when something changes. "
         "Each note says what it means for people who build or run AI.")
CSP = "default-src 'none'; style-src 'self'; img-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'"
TABS = (("index", "Latest"), ("archive", "Archive"), ("forecasts", "Forecasts"), ("how", "How it works"), ("status", "Status"))


def e(value):
    return escape(str(value))


def minute(value):
    return value[:16].replace("T", " ")


def number(value):
    return f"{value:,}" if isinstance(value, int) else f"{value:,.1f}".rstrip("0").rstrip(".")


def link(key, label):
    return f'<a href="{e(key)}.html">{e(label)}</a>'


def outside(url, label):
    return f'<a href="{e(url)}"{"" if url.startswith("../") else OUT}>{e(label)}</a>'


OUT = ' rel="noopener noreferrer"'


def cell(value):
    return outside(value["url"], value["text"]) if isinstance(value, dict) else e(value)


def table(title, columns, rows):
    head = "".join(f"<th>{e(c)}</th>" for c in columns)
    body = "".join("<tr>" + "".join(f'<td data-label="{e(c)}">{cell(v)}</td>' for c, v in zip(columns, r)) + "</tr>" for r in rows)
    kind = "journal-table" if len(columns) > 2 else "pair-table"
    wrap = "table-scroll journal-wrap" if len(columns) > 2 else "table-scroll"
    return (f'<h2 class="table-title">{e(title)}</h2><div class="{wrap} mt-3" tabindex="0" role="region" aria-label="{e(title)}">'
            f'<table class="{kind}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')


def page(key, title, content, about=ABOUT):
    here = key if key in dict(TABS) else "how" if key == "verify" else ""
    current = ' aria-current="page"'
    tabs = "".join(f'<a href="{k}.html"{current if k == here else ""}>{v}</a>' for k, v in TABS)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{e(title)} — {NAME}</title>
<meta name="description" content="{e(about)}">
<link rel="icon" type="image/svg+xml" href="../assets/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon.png">
<link rel="apple-touch-icon" sizes="180x180" href="../assets/apple-touch-icon.png">
<link rel="stylesheet" href="../style.css">
<link rel="stylesheet" href="../journal.css">
<link rel="alternate" type="application/atom+xml" title="{NAME}" href="atom.xml">
</head>
<body>
<a class="skip-link" href="#main-content">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand-link" href="../index.html">
      <img class="brand-mark" src="../assets/logo-mark.svg" width="34" height="34" alt="Richmond Towers citadel brick tower mark">
      <span class="brand-wordmark">RICHMOND TOWERS</span>
    </a>
    <nav class="site-nav" aria-label="Primary"><a href="../index.html">Home</a><a href="../findings.html">Findings</a><a href="../papers.html">Papers</a><a href="../method.html">Method</a><a href="../tests/index.html">Tests</a><a href="index.html" aria-current="page">Journal</a></nav>
  </div>
</header>
<main id="main-content">
<nav class="wrap journal-tabs" aria-label="Journal">{tabs}</nav>
{content}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <a class="jqf-lockup" href="https://jqfreeman.com"{OUT}>
        <img src="../assets/mark.png" width="32" height="28" alt="JQ Freeman mark">
        <span class="jqf-wordmark">JQ Freeman</span>
      </a>
      <div class="footer-links">
        <a href="atom.xml">Atom feed</a>
        <a href="index.json">Machine copy</a>
        <a href="verify.html">Check the log</a>
        <a href="../disclosure.html">Report a flaw</a>
        <a href="../assets/font-licenses.txt">Font licenses</a>
      </div>
    </div>
    <p class="footer-note">Written by code from public records. No person reviews a note before it appears. Data may be late or incomplete. General research, not investment, legal or compliance advice.</p>
  </div>
</footer>
</body>
</html>
"""


def card(n):
    return (f'<article class="note-card"><p class="note-meta">{e(LABEL[n["job"]])} · {short_date(n["asof"])}</p>'
            f'<h2>{link(n["id"], n["title"])}</h2><p>{e(n["short"])}</p></article>')


def expects(level, band):
    return number(level) + (f", give or take {number(band)}" if band else " exactly")


def note_page(n, fixes):
    fixed = "".join(f'<div class="notice notice-limit mt-5"><p><strong>Correction, {e(c["date"])}:</strong> {e(c["text"])}</p></div>' for c in fixes)
    if n["job"] == "digest":
        body = "".join(f'<article class="note-card"><p class="note-meta">{e(r[0])} · {short_date(r[2])}</p><h2>{link(i, r[1])}</h2></article>'
                       for i, r in zip(n["related"], n["tables"][0]["rows"]))
        quoted, heading = "", "How to use this"
    else:
        body = "".join(table(t["title"], t["columns"], t["rows"]) for t in n["tables"])
        quoted, heading = f'<p class="note-meta mt-3">{NOTICE}</p>', "What to do"
    tests = "".join(f"<li>{e(label)}: we expect {expects(level, band)}. Simplest guess, same as now: {expects(simple, band)}."
                    + (f" Scored on or after {long_date(after[0])}." if after else "") + "</li>"
                    for label, level, band, simple, *after in n.get("tests", []))
    if tests:
        tests = f'<h2 class="table-title">Our forecast</h2><ul class="prose-list">{tests}</ul><p class="mt-3">{link("forecasts", "See how past forecasts did")}</p>'
    sources = "".join(f'<li>{outside(s["url"], s["url"] if len(s["url"]) < 130 else s["url"][:127] + "...")}<br>Read {minute(s["utc"])} UTC'
                      + (f", {number(s['pages'])} pages" if "pages" in s else "") + f'<br><code>SHA-256 {e(s["sha256"])}</code></li>' for s in n["sources"])
    return page(n["id"], n["title"], f"""<article class="section">
  <div class="wrap note-body">
    <p class="kicker">{e(LABEL[n["job"]])}</p>
    <h1>{e(n["title"])}</h1>
    <p class="lead mt-3">{e(n["summary"])}</p>
    <p class="note-meta mt-3">Data from {long_date(n["asof"])} · Published {long_date(n["posted"])} (UTC)</p>
    {fixed}
    <div class="notice mt-5"><p><strong>{heading}:</strong> {e(ADVICE[n["job"]])}</p></div>
    {body}
    {quoted}
    {tests}
    <h2 class="table-title">Where this comes from</h2>
    <p class="mt-3">{e(n["credit"])} {" · ".join(outside(u, t) for t, u in REFS[n["job"]])}</p>
    <ul class="source-list">{sources}</ul>
    <p class="note-meta mt-3">Written by code; no person reviewed it first. <a href="{e(n["id"])}.json">Exact record (JSON)</a> · {link("how", "How it works")}</p>
  </div>
</article>""", n["short"])


def machine(notes, fixes, head, run, updated):
    """Copies for programs and AI readers: an index, one plain-text page and a feed. Corrections are in all three."""
    advice = lambda n: ("" if n["job"] == "digest" else "What to do: ") + ADVICE[n["job"]]
    wrong = lambda n: [f"Correction, {c['date']}: {c['text']}" for c in fixes.get(n["id"], [])]
    index = json.dumps(dict(
        name=NAME, url=BASE, about=ABOUT, notice=NOTICE, reviewed_by_a_person=False, run=run["run"], updated=updated,
        log=dict(url=BASE + "claims.jsonl", head=head, how_to_check=BASE + "verify.html"),
        notes=[dict(id=n["id"], topic=LABEL[n["job"]], title=n["title"], asof=n["asof"], posted=n["posted"], short=n["short"], means=ADVICE[n["job"]],
                    corrections=[dict(date=c["date"], text=c["text"]) for c in fixes.get(n["id"], [])],
                    html=f"{BASE}{n['id']}.html", json=f"{BASE}{n['id']}.json", sha256=n["sha256"]) for n in notes]), ensure_ascii=False, indent=1) + "\n"
    lines = [f"# {NAME}", "", ABOUT + " No person reviews a note before it appears.", "", f"> {NOTICE}", ""]
    for n in notes[:30]:
        lines += [f"## {n['title']}", "", f"{LABEL[n['job']]}. Data from {n['asof']}. {BASE}{n['id']}.html", "", n["summary"], ""]
        lines += [line for text in wrong(n) for line in (text, "")] + [advice(n), ""]
    items = "".join(f"""<entry><title>{e(n["title"])}</title><id>{BASE}{n["id"]}</id><link href="{BASE}{n["id"]}.html"/>
<updated>{max([n["posted"], *(c["logged"] for c in fixes.get(n["id"], []))])}</updated><summary>{e(" ".join([*wrong(n), n["summary"], advice(n)]))}</summary></entry>""" for n in notes[:40])
    feed = f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom"><title>{NAME}</title><id>{BASE}</id><link href="{BASE}atom.xml" rel="self"/>
<author><name>Richmond Towers</name></author><updated>{updated}</updated>{items}</feed>
"""
    return {"index.json": index, "index.md": "\n".join(lines), "atom.xml": feed}


def scores(forecasts):
    rows = []
    for job in ORDER:
        group = [c for c in forecasts if c["job"] == job]
        done = [c for c in group if "result" in c]
        ours, simple, n = sum(c["result"] == "Hit" for c in done), sum(c["naive"] == "Hit" for c in done), len(done)
        verdict = ("No results yet" if not n else "Too few to judge" if n < 10 else
                   "Better than the simple guess" if ours > simple else "Not better than the simple guess")
        if group:
            rows.append([LABEL[job], f"{ours} of {n}", f"{simple} of {n}", str(len(group) - n), verdict])
    return rows


def forecast_card(c):
    result = ""
    if "result" in c:
        result = (f". The number came in at {number(c['actual'])}. The simplest guess was {'right' if c['naive'] == 'Hit' else 'wrong'}. "
                  f"{link(c['checked'], 'Result')}")
    state = "Waiting" if "result" not in c else "Right" if c["result"] == "Hit" else "Wrong"
    return (f'<article class="note-card"><p class="note-meta">{link(c["origin"], "Made " + short_date(c["posted"]))}</p><h3>{e(c["label"])}</h3>'
            f'<p>We expect {expects(c["level"], c["band"])}. Simplest guess: {number(c["baseline"])}.'
            + (f" Scored on or after {long_date(c['after'])}." if "after" in c else "") + f"</p><p><strong>{state}</strong>{result}</p></article>")


def build(notes, forecasts, fixes, head, run):
    """Every file the website shows, except the log and the records themselves, which are copied byte for byte."""
    rank = {job: i for i, job in enumerate(ORDER)}
    notes = sorted(sorted(notes, key=lambda n: rank[n["job"]]), key=lambda n: n["posted"][:13], reverse=True)
    updated = max([n["posted"] for n in notes] + [c["logged"] for group in fixes.values() for c in group], default=run["run"])
    files = machine(notes, fixes, head, run, updated)
    for n in notes:
        files[n["id"] + ".html"] = note_page(n, fixes.get(n["id"], []))
    done = [c for c in forecasts if "result" in c]
    tally = f"{sum(c['result'] == 'Hit' for c in done)} right · {sum(c['result'] == 'Miss' for c in done)} wrong · {len(forecasts) - len(done)} waiting"

    seen, front, rest = set(), [], []
    for n in notes:
        (rest if n["job"] in seen else front).append(n)
        seen.add(n["job"])
    topics = [(job, run["topics"][job]) for job in ORDER if job in run["topics"]]
    beats = "".join(f'<li><span>{e(LABEL[j])}</span> <span class="{"ok" if t["ok"] else "late"}">{short_date(t["success"]) if t["success"] else "Not yet"}</span></li>'
                    for j, t in topics if j != "digest")
    files["index.html"] = page("index", "Latest notes", f"""<section class="page-head journal-head">
  <div class="wrap">
    <p class="kicker">Journal</p>
    <h1>What changed in AI security</h1>
    <p class="lead">{ABOUT} Every note links to its source.</p>
  </div>
</section>
<section class="section" aria-label="Latest notes">
  <div class="wrap journal-grid">
    <div class="note-list">{"".join(card(n) for n in (front + rest)[:14]) or "<p>No notes yet.</p>"}
      <p class="mt-5">{link("archive", "All notes →")}</p></div>
    <aside class="journal-side" aria-label="Journal health">
      <div class="card"><h2>Last good check</h2><ul class="beat-list">{beats}</ul></div>
      <div class="card"><h2>Forecasts</h2><p>{tally}</p><p>{link("forecasts", "See every forecast →")}</p></div>
      <div class="card"><h2>For AI readers</h2><p><a href="index.json">index.json</a> · <a href="index.md">index.md</a> · <a href="atom.xml">atom.xml</a></p></div>
    </aside>
  </div>
</section>""")
    files["archive.html"] = page("archive", "Archive", '<section class="section"><div class="wrap note-body"><h1>Archive</h1><div class="note-list mt-5">'
                                 + "".join(card(n) for n in notes) + "</div></div></section>")
    rows = scores(forecasts)
    files["forecasts.html"] = page("forecasts", "Forecasts", f"""<section class="section"><div class="wrap note-body"><h1>Forecasts</h1>
<p class="lead mt-3">Before the next number arrives, we write down what we expect. Code scores it when the number lands, next to the simplest guess: that nothing changes.</p>
<p class="mt-3"><strong>{tally}</strong></p>
{table("By topic", ["Topic", "We were right", "Simplest guess was right", "Waiting", "So far"], rows) if rows else ""}
<p class="mt-3">{RULE}</p>
<div class="note-list mt-5">{"".join(forecast_card(c) for c in reversed(forecasts))}</div></div></section>""")

    how = "".join(f"<h3>{e(LABEL[j])}</h3><p>{e(METHOD[j])}</p>" for j in ORDER)
    files["how.html"] = page("how", "How it works", f"""<section class="section"><div class="wrap note-body prose"><h1>How it works</h1>
<p class="lead mt-3">{ABOUT}</p>
<h2>What to expect</h2>
<ul class="prose-list"><li>Each note is fixed wording that code fills in with numbers, dates, IDs and product names from a fixed list. Text from a source appears only inside tables. No AI model runs when a note is made, and no person reviews one before it appears.</li>
<li>A note appears when a source changes, or when a weekly or monthly count is due. Quiet days have no notes.</li>
<li>Each note keeps the address, time and SHA-256 fingerprint of what we read. Some sources change later, so a new download can differ.</li>
<li>We publish forecasts before the next number arrives and keep the wrong ones.</li>
<li>A published note is never edited. If one is wrong, a dated correction is added to its page, the log, <a href="index.json">index.json</a> and the feed. It gives the right number or says not to rely on the note. The note's own JSON file stays as it was.</li>
<li>The advice on a page is our current advice for its topic, so it can improve after a note is published. The note's JSON file keeps the advice it was published with.</li></ul>
<h2>What we measure</h2>{how}
<h2>How it is protected</h2>
<ul class="prose-list"><li>The part that reads the internet holds no key that can publish.</li>
<li>The part that publishes reads no outside source, and it sends only data, never pages.</li>
<li>This website works out every sentence again from the numbers it was sent, using its own copy of the wording, and refuses a note that says anything else. It then builds every page itself. The pages have no scripts, and outside links must match a fixed list.</li>
<li>The log may only grow, and every note must match its fingerprint in the log.</li>
<li>The publishing key cannot reach our numbered cases or any other page on this site.</li></ul>
<h2>Limits</h2>
<ul class="prose-list"><li>A source can be wrong, late or incomplete, and we repeat what it says.</li>
<li>Absence from a list is not proof of safety.</li>
<li>If our own reader or publisher were taken over, false numbers, dates, IDs and corrections could pass these checks until someone noticed. So could false text inside tables, including a false instruction or a web address written as plain text. Our sentences, our advice, the code of these pages and the list of sites we link to could not be changed that way.</li>
<li>Our first seven notes were published just before this rule began. Their sentences were checked for links and code, but not worked out again here.</li>
<li>Someone who took over this website could change any page and rewrite the log. Anyone who saved an earlier log fingerprint could show it. {link("verify", "How to check the log")}.</li></ul></div></section>""")
    files["verify.html"] = page("verify", "Check the log", f"""<section class="section"><div class="wrap note-body prose"><h1>Check the log yourself</h1>
<p class="lead mt-3">Every note, forecast, result and correction is one line in a public log. Each line carries the fingerprint of the line before it, so a later edit breaks the chain.</p>
<p class="mt-5">Current log fingerprint:<br><code>{head}</code></p>
<ol class="prose-list"><li>Save that fingerprint somewhere we cannot change, with today's date. Download <a href="claims.jsonl">the log</a>.</li>
<li>Start with a fingerprint of 64 zeros. Read each line as a JSON object and check that <code>previous</code> equals the last fingerprint.</li>
<li>Remove <code>hash</code>. Write the rest in Python as <code>json.dumps(line, sort_keys=True, separators=(",", ":"))</code> and take the SHA-256. It must equal the <code>hash</code> you removed. That is the next fingerprint.</li>
<li>The last one must match the fingerprint above, and every fingerprint you saved earlier must appear along the way.</li>
<li>Each <code>note</code> line holds the SHA-256 of that note's JSON file on this site.</li></ol>
<p class="mt-5">This shows whether the record was changed. It does not show who wrote it or whether a source was right.</p></div></section>""")
    health = [[LABEL[j], "Working" if t["ok"] else "Last check failed", minute(t["success"]) or "Not yet",
               short_date(t["asof"]) if t["asof"] else "None yet"] for j, t in topics]
    last = run["failures"]
    files["status.html"] = page("status", "Status", f"""<section class="section"><div class="wrap note-body"><h1>Status</h1>
<p class="lead mt-3">Last run: {minute(run["run"])} UTC. The journal checks its sources three times a day.</p>
{table("Topics", ["Topic", "State", "Last good check (UTC)", "Newest data"], health) if health else ""}
<p class="mt-5">Recent source failures: {last["count"]} kept on record{f", latest {minute(last['latest'])} UTC ({LABEL[last['topic']]})" if last["topic"] else ""}.</p>
<p class="mt-3">Code fingerprint (SHA-256):<br><code>{e(run["engine"])}</code></p></div></section>""")
    return files


def fingerprint(body):
    return hashlib.sha256(body).hexdigest()
