"""Take new journal records from the public output repo, refuse anything unexpected, then build the pages here.

This runs in the website's own repo and writes only the journal/ folder. The publisher sends data, never pages. A publisher
that has been taken over cannot add a script or an unlisted link, cannot change our advice, and cannot switch these checks off."""
import json
import re
import shutil
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import journal_pages as pages
from journal_pages import fingerprint

NAME = re.compile(rf"(?:{'|'.join(pages.ORDER)})-20\d\d-\d\d-\d\d", re.A)
HEX = re.compile(r"[0-9a-f]{64}")
DAY = re.compile(r"20\d\d-\d\d-\d\d", re.A)
MOMENT = re.compile(r"20\d\d-\d\d-\d\dT\d\d:\d\d:\d\d\+00:00", re.A)
FILE_LIMIT, TOTAL_LIMIT, COUNT_LIMIT, NEW_LIMIT = 4_000_000, 100_000_000, 5_000, 30
# Outside text: visible Latin letters, digits and common marks. Nothing hidden, stacked or direction-changing.
PLAIN = re.compile("[ -~\u00a1-\u00ac\u00ae-\u017e\u2013\u2014\u2018\u2019\u201c\u201d\u2022\u2026\u2192]+")
# Our own sentences: nothing that a web page, feed or Markdown reader could turn into a tag or a link.
PROSE = re.compile("[A-Za-z0-9 .,:;'\"()%/$+&?\u2013\u2014\u2019-]+")
QUERY = r"[A-Za-z0-9=&%+.:_-]{1,1500}"
SOURCE = re.compile("|".join((
    r"https://github\.com/cisagov/kev-data/commits/develop/known_exploited_vulnerabilities\.json\.atom",
    r"https://raw\.githubusercontent\.com/cisagov/kev-data/[0-9a-f]{40}/known_exploited_vulnerabilities\.json",
    r"https://api\.github\.com/advisories\?" + QUERY,
    r"https://github\.com/github/github-mcp-server/releases\.atom",
    r"https://codeload\.github\.com/github/github-mcp-server/tar\.gz/refs/tags/v\d{1,4}\.\d{1,4}\.\d{1,4}",
    r"https://efts\.sec\.gov/LATEST/search-index\?" + QUERY,
    r"https://registry\.modelcontextprotocol\.io/v0\.1/servers\?" + QUERY,
    r"https://sanctionslistservice\.ofac\.treas\.gov/api/PublicationPreview/exports/SDN\.XML")), re.A)
LINK = re.compile("|".join((
    r"https://www\.cve\.org/CVERecord\?id=CVE-\d{4}-\d{4,7}",
    r"https://github\.com/advisories/GHSA(?:-[a-z0-9]{4}){3}",
    r"https://www\.sec\.gov/Archives/edgar/data/\d{1,10}/\d{18}/\d{10}-\d{2}-\d{6}-index\.htm")), re.A)
FIELDS = {"id", "job", "topic", "posted", "means", "title", "asof", "short", "summary", "tables", "sources", "credit", "notice",
          "reviewed_by_a_person", "engine", "observed", "tests", "facts", "related"}
CLAIM = {"job", "posted", "asof", "origin", "label", "level", "band", "baseline", "after", "rule"}
EVENT = dict(note={"note", "sha256"}, claim={"data"}, resolution={"claim", "data"}, correction={"note", "data"})


class Refused(ValueError):
    pass


def need(ok, why):
    if not ok:
        raise Refused("Refused: " + why)


def plain(value, limit, what, pattern=PLAIN):
    need(pattern.fullmatch(value) and len(value) <= limit and value == value.strip(), what)


def prose(value, limit, what):
    plain(value, limit, what, PROSE)
    need("//" not in value and "www." not in value.lower(), what)


def number(value, what):
    need(type(value) in (int, float) and abs(value) < 1e12, what)


def matches(pattern, value, what):
    need(pattern.fullmatch(value), what)


def day(value, what):
    matches(DAY, value, what)
    return date.fromisoformat(value)


def moment(value, what):
    matches(MOMENT, value, what)
    return datetime.fromisoformat(value)


def row(c):
    """Check one forecast and give it as a list: label, expected number, margin, simplest guess and, if it waits for a date, that date."""
    prose(c["label"], 120, "forecast label")
    for key in ("level", "band", "baseline"):
        number(c[key], "forecast number")
    need(0 <= c["band"] <= max(10, abs(c["level"])), "forecast margin")
    if "after" in c:
        day(c["after"], "forecast date")
    return [c[key] for key in ("label", "level", "band", "baseline", "after") if key in c]


def check_note(name, note):
    """The exact shape of one record. Anything else is refused, never repaired. Its forecasts are checked against the log.
    A missing field is refused too, because every required field is read here."""
    need(set(note) <= FIELDS, "record fields")
    job = note["job"]
    need(name == note["id"] == f"{job}-{note['asof']}", "record name")
    need(day(note["asof"], "source date") <= moment(note["posted"], "publication time").date(), "source date after publication")
    need(note["reviewed_by_a_person"] is False, "review mark")
    matches(HEX, note["engine"], "code fingerprint")
    for key, text in pages.fixed(job).items():
        need(note[key] == text or (key, job, note[key]) in pages.OLD, key + " is not the website's own wording")
    for key, limit in dict(title=140, short=180, summary=900).items():
        prose(note[key], limit, key)
    need(1 <= len(note["tables"]) <= (1 if job == "digest" else 3), "tables")
    for t in note["tables"]:
        need(set(t) == {"title", "columns", "rows"}, "table fields")
        prose(t["title"], 120, "table title")
        need(type(t["columns"]) is list and 1 <= len(t["columns"]) <= 6 and 1 <= len(t["rows"]) <= 60, "table size")
        for c in t["columns"]:
            prose(c, 40, "column")
        for cells in t["rows"]:
            need(type(cells) is list and len(cells) == len(t["columns"]), "row width")
            for cell in cells:
                if isinstance(cell, dict):
                    need(set(cell) == {"text", "url"}, "link fields")
                    matches(LINK, cell["url"], "link address")
                    plain(cell["text"], 60, "link text")
                else:
                    plain(cell, 180, "cell")
    need(1 <= len(note["sources"]) <= (80 if job == "digest" else 12), "sources")
    for s in note["sources"]:
        need(set(s) <= {"url", "utc", "sha256", "bytes", "pages"}, "source fields")
        matches(SOURCE, s["url"], "source address")
        moment(s["utc"], "source time")
        matches(HEX, s["sha256"], "source fingerprint")
        for key in {"bytes", "pages"} & set(s):
            need(type(s[key]) is int and 0 < s[key] < 10**9, "source size")
    need(("observed" in note) == (job not in ("aiuse", "flaws", "digest")), "observed number")
    number(note.get("observed", 0), "observed number")
    need(type(note.get("tests", [])) is list and len(note.get("tests", [])) <= 3, "number of forecasts")
    for t in note.get("tests", []):
        need(type(t) is list and len(t) in (4, 5), "forecast")
        row(dict(zip(("label", "level", "band", "baseline", "after"), t)))
    for key, value in note.get("facts", {}).items():
        plain(key, 20, "fact name")
        for item in value if isinstance(value, list) else [value]:
            plain(item, 80, "fact") if isinstance(item, str) else number(item, "fact")
    need((job == "digest") == ("related" in note), "related notes")


def standard(body, what):
    """Parse JSON that is written in exactly one way, so no other reader can see something different."""
    text = body.decode("utf-8")
    value = json.loads(text)
    need(json.dumps(value, ensure_ascii=False, allow_nan=False, indent=1) + "\n" == text, what + ": not in standard form")
    return value


def chain(body):
    """Recompute every link, time and score in the log. Returns the last fingerprint and time, then notes, forecasts and corrections."""
    head, last, notes, forecasts, fixes = "0" * 64, "", {}, {}, {}
    text = body.decode("ascii")
    for line in text.split("\n")[:-1]:
        event = json.loads(line)
        need(json.dumps(event, separators=(",", ":"), allow_nan=False) == line, "log line not in standard form")
        mark = event.pop("hash")
        need(event["previous"] == head, "log chain")
        head = fingerprint(json.dumps(event, sort_keys=True, separators=(",", ":"), allow_nan=False).encode())
        need(head == mark, "log fingerprint")
        moment(event["logged"], "log time")
        need(event["logged"] >= last, "log times are out of order")
        last = event["logged"]
        need(EVENT.get(event["type"]) == set(event) - {"type", "previous", "logged"}, "log line fields")
        data, about = event.get("data"), event.get("note")
        if event["type"] == "note":
            need(about not in notes, "note line")
            notes[about] = dict(sha256=event["sha256"], logged=last)
        elif event["type"] == "correction":
            need(about in notes and set(data) == {"date", "text"}, "correction")
            need(data["date"] == last[:10], "correction date")
            prose(data["text"], 600, "correction text")
            fixes.setdefault(about, []).append(dict(data, logged=event["logged"]))
        elif event["type"] == "claim":
            need(set(data) <= CLAIM, "forecast fields")
            need(data["rule"] == pages.RULE or ("rule", "", data["rule"]) in pages.OLD, "forecast rule is not the website's own wording")
            forecasts[mark] = data
        else:
            need(set(data) == {"actual", "result", "naive", "checked"}, "result fields")
            c = forecasts[event["claim"]]
            need("result" not in c, "forecast scored twice")
            for key, guess in (("result", "level"), ("naive", "baseline")):
                need(data[key] == ("Hit" if abs(data["actual"] - c[guess]) <= c["band"] else "Miss"), "forecast scored wrongly")
            c.update(data)
    need(not text or text.endswith("\n"), "log end")
    return head, last, notes, list(forecasts.values()), fixes


def check_run(run, now):
    need(set(run) == {"run", "engine", "topics", "failures"}, "run fields")
    need(moment(run["run"], "run time") <= now, "run time")
    matches(HEX, run["engine"], "code fingerprint")
    need(set(run["topics"]) <= set(pages.ORDER), "run topics")
    for t in run["topics"].values():
        need(set(t) == {"ok", "success", "asof"} and type(t["ok"]) is bool, "topic state")
        need(t["success"] == "" or moment(t["success"], "topic time") <= now, "topic time")
        need(t["asof"] == "" or day(t["asof"], "topic date") <= now.date(), "topic date")
    f = run["failures"]
    need(set(f) == {"count", "latest", "topic"} and type(f["count"]) is int and 0 <= f["count"] <= 50, "failure count")
    need(f["topic"] in ("", *pages.ORDER) and (f["topic"] == "") == (f["latest"] == ""), "failure topic")
    need(f["latest"] == "" or moment(f["latest"], "failure time") <= now, "failure time")


def check(files, published=b"", now=None):
    """Hold everything to the rules above and to the log already on the website. Returns what the pages are built from.
    Anything wrong, including data of the wrong kind, comes out as Refused."""
    try:
        return examine(files, published, (now or datetime.now(timezone.utc)) + timedelta(minutes=10))
    except Refused:
        raise
    except (ArithmeticError, AttributeError, LookupError, RecursionError, TypeError, ValueError) as why:
        raise Refused(f"Refused: malformed data ({type(why).__name__})") from why


def examine(files, published, now):
    log = files["claims.jsonl"]
    need(log.startswith(published), "the log does not continue the published one")
    head, last, listed, forecasts, fixes = chain(log)
    need(not last or moment(last, "log time") <= now, "log time is in the future")
    need(not published or len(listed) - len(chain(published)[2]) <= NEW_LIMIT, "too many new notes at once")
    need(set(files) == {"claims.jsonl", "run.json"} | {name + ".json" for name in listed}, "notes and log disagree")
    notes, made = {}, {name: [] for name in listed}
    for c in forecasts:
        need(c["origin"] in made, "forecast without a note")
        made[c["origin"]].append(c)
    for name, line in listed.items():
        body = files[name + ".json"]
        need(fingerprint(body) == line["sha256"], "note fingerprint: " + name)
        note = notes[name] = standard(body, name)
        check_note(name, note)
        wait = moment(line["logged"], "log time") - moment(note["posted"], "publication time")
        need(timedelta(0) <= wait <= timedelta(minutes=10), "publication time differs from the log: " + name)
        need(json.dumps([row(c) for c in made[name]]) == json.dumps(note.get("tests", [])) and
             all(c[key] == note[key] for c in made[name] for key in ("job", "posted", "asof")), "forecasts differ from the log: " + name)
        if "related" in note:
            need(note["tables"][0]["rows"] == [[notes[k][key] for key in ("topic", "short", "asof")] for k in note["related"]], "week in review differs from its notes")
    order = list(listed)
    for c in forecasts:
        later = (notes[name] for name in order[order.index(c["origin"]) + 1:])
        due = next((n for n in later if n["job"] == c["job"] and "observed" in n and n["asof"] > max(c["posted"][:10], c["asof"])
                    and n["asof"] >= c.get("after", "")), {})
        need(json.dumps([c.get("checked"), c.get("actual")]) == json.dumps([due.get("id"), due.get("observed")]), "forecast not scored against the first note due")
    run = standard(files["run.json"], "run.json")
    check_run(run, now)
    return dict(notes=[dict(n, sha256=listed[k]["sha256"]) for k, n in notes.items()], forecasts=forecasts, fixes=fixes, head=head, run=run)


def read(repo):
    """Read blobs straight from the commit, so links, hooks and odd file modes never touch the disk."""
    def git(*args):
        return subprocess.run(["git", "-C", str(repo), *args], check=True, stdout=subprocess.PIPE).stdout
    files, total = {}, 0
    with subprocess.Popen(["git", "-C", str(repo), "ls-tree", "-z", "--long", "HEAD"], stdout=subprocess.PIPE) as listing:
        rows = [r for r in listing.stdout.read(1_000_000).split(b"\0") if r]
        need(not listing.stdout.read(1) and len(rows) <= COUNT_LIMIT, "too many files")
    for line in rows:
        meta, name = line.split(b"\t", 1)
        mode, _, oid, size = meta.decode("ascii").split()
        name = name.decode("ascii", "replace")
        if name == "README.md":
            continue
        need(mode == "100644", "not a plain file: " + name[:80])
        need(name in ("claims.jsonl", "run.json") or (name.endswith(".json") and NAME.fullmatch(name[:-5])), "unexpected file: " + name[:80])
        total += int(size)
        need(int(size) <= FILE_LIMIT and total <= TOTAL_LIMIT, "too large: " + name)
        files[name] = git("cat-file", "blob", oid)
    need({"claims.jsonl", "run.json"} <= set(files), "a required file is missing")
    return files


def main(repo, target):
    files, target = read(Path(repo)), Path(target)
    old = target / "claims.jsonl"
    need(not target.is_symlink() and not old.is_symlink(), "journal folder is a link")
    view = check(files, old.read_bytes() if old.exists() else b"")
    built = {name: text.encode() for name, text in pages.build(**view).items()}
    built.update({name: body for name, body in files.items() if name != "run.json"})
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir()
    for name, body in built.items():
        (target / name).write_bytes(body)
    print("Checked", len(view["notes"]), "notes and built", len(built), "files. Log", view["head"])


if __name__ == "__main__":
    try:
        main(*sys.argv[1:3])
    except Refused as why:
        raise SystemExit(str(why))
