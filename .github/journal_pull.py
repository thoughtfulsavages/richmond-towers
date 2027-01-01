"""Take new journal records from the public output repo, refuse anything unexpected, then build the pages here.

This runs in the website's own repo and writes only the journal/ folder. The publisher sends numbers, dates, IDs and table
rows, never pages. The website works out every sentence again from its own copy of journal_topics.py and refuses a record that
says anything else. A publisher that has been taken over cannot change those rules or switch these checks off."""
import json
import re
import shutil
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import journal_pages as pages
import journal_topics as topics
from journal_pages import fingerprint

NAME = re.compile(rf"(?:{'|'.join(topics.ORDER)})-{topics.DAY}", re.A)
HEX = re.compile(r"[0-9a-f]{64}")
DAY = re.compile(topics.DAY, re.A)
MOMENT = re.compile(topics.DAY + r"T\d\d:\d\d:\d\d\+00:00", re.A)
FILE_LIMIT, TOTAL_LIMIT, COUNT_LIMIT, NEW_LIMIT = 4_000_000, 100_000_000, 5_000, 150  # bytes, bytes, files, new log lines
SLACK = timedelta(minutes=10)
RESULT = {"actual", "result", "naive", "checked"}
EVENT = dict(note={"note", "sha256"}, claim={"data"}, resolution={"claim", "data"}, correction={"note", "data"})


class Refused(ValueError):
    pass


def need(ok, why):
    if not ok:
        raise Refused("Refused: " + why)


def matches(pattern, value, what):
    need(pattern.fullmatch(value), what)


def day(value, what):
    matches(DAY, value, what)
    return date.fromisoformat(value)


def moment(value, what):
    matches(MOMENT, value, what)
    return datetime.fromisoformat(value)


def exact(value):
    """One spelling for each value, so 1, 1.0 and true never pass for each other."""
    return json.dumps(value, sort_keys=True, allow_nan=False)


def seal(event):
    """The fingerprint of one log line."""
    return fingerprint(json.dumps(event, sort_keys=True, separators=(",", ":"), allow_nan=False).encode())


def holds(cell, kind):
    """Is this cell what its column may hold? A link shows the ID in its own address and nothing else."""
    if kind not in topics.LINKS:
        return topics.fits(cell, kind)
    return (set(cell) == {"text", "url"} and topics.fits(cell["text"], kind)
            and topics.fits(cell["url"], topics.LINKS[kind].format(cell["text"], cell["text"].replace("-", ""))))


def check_sources(job, sources, posted):
    need(1 <= len(sources) <= 12, "number of sources")
    for s in sources:
        need({"url", "utc", "sha256"} <= set(s) <= {"url", "utc", "sha256", "bytes", "pages"}, "source fields")
        need(topics.fits(s["url"], topics.SOURCE[job]), "source address")
        need(moment(s["utc"], "source time") <= posted + SLACK, "source time")
        matches(HEX, s["sha256"], "source fingerprint")
        need(all(topics.fits(s[key], int) for key in {"bytes", "pages"} & set(s)), "source size")


def check_note(name, note, earlier):
    """Hold one new record to what this website would write from the same numbers. Nothing is ever repaired."""
    job, asof, posted = note["job"], note["asof"], moment(note["posted"], "publication time")
    need(name == f"{job}-{asof}", "record name")
    need(day(asof, "source date") <= posted.date(), "source date after publication")
    need(all(n["asof"] < asof for n in earlier if n["job"] == job), "source date does not move forward")
    matches(HEX, note["engine"], "code fingerprint")
    need(job == "digest" or topics.fits(note["facts"], topics.FACTS[job]), "numbers")
    made = topics.write(job, asof, note.get("facts"), earlier)
    for t, sent in zip(made["tables"], note["tables"], strict=True):
        if "cells" in t:  # the only place where text from outside may stand
            cells, size, rows = t.pop("cells"), t.pop("size"), sent["rows"]
            need(type(rows) is list and len(rows) == size and all(
                type(r) is list and len(r) == len(cells) and all(map(holds, r, cells)) for r in rows), "table rows")
            t["rows"] = rows
    made.update(id=name, job=job, asof=asof, posted=note["posted"], engine=note["engine"], reviewed_by_a_person=False)
    if job != "digest":
        check_sources(job, note["sources"], posted)
        made.update(facts=note["facts"], sources=note["sources"])
    need(set(note) == set(made), "record fields")
    for key, value in made.items():
        need(exact(note[key]) == exact(value), key + " is not what this website would write")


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
    need(not text or text.endswith("\n"), "log end")
    for line in text.split("\n")[:-1]:
        event = json.loads(line)
        need(json.dumps(event, separators=(",", ":"), allow_nan=False) == line, "log line not in standard form")
        mark = event.pop("hash")
        need(event["previous"] == head, "log chain")
        head = seal(event)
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
            need(about in notes and (data == {} or set(data) == {"wrong", "right"} and
                                     all(topics.fits(v, topics.VALUE) for v in data.values())), "correction")
            fixes.setdefault(about, []).append(dict(date=last[:10], logged=last, text=topics.correction(data)))
        elif event["type"] == "claim":
            need(not RESULT & set(data), "forecast fields")
            forecasts[mark] = data
        else:
            need(set(data) == RESULT, "result fields")
            c = forecasts[event["claim"]]
            need("result" not in c, "forecast scored twice")
            for key, guess in (("result", "level"), ("naive", "baseline")):
                need(data[key] == ("Hit" if abs(data["actual"] - c[guess]) <= c["band"] else "Miss"), "forecast scored wrongly")
            c.update(data)
    return head, last, notes, forecasts, fixes


def due(forecast, later):
    """The note that settles a forecast: the first one after it on the same topic with data from a later day, and from the month stated if there is one."""
    return next((n for n in later if n["job"] == forecast["job"] and n["asof"] > max(forecast["posted"][:10], forecast["asof"])
                 and n["asof"].startswith(forecast.get("after", "")[:7])), None)


def check_run(run, now):
    need(set(run) == {"run", "engine", "topics", "failures"}, "run fields")
    need(moment(run["run"], "run time") <= now, "run time")
    matches(HEX, run["engine"], "code fingerprint")
    need(set(run["topics"]) <= set(topics.ORDER), "run topics")
    for t in run["topics"].values():
        need(set(t) == {"ok", "success", "asof"} and type(t["ok"]) is bool, "topic state")
        need(t["success"] == "" or moment(t["success"], "topic time") <= now, "topic time")
        need(t["asof"] == "" or day(t["asof"], "topic date") <= now.date(), "topic date")
    f = run["failures"]
    need(set(f) == {"count", "latest", "topic"} and type(f["count"]) is int and 0 <= f["count"] <= 50, "failure count")
    need(f["topic"] in ("", *topics.ORDER) and (f["topic"] == "") == (f["latest"] == ""), "failure topic")
    need(f["latest"] == "" or moment(f["latest"], "failure time") <= now, "failure time")


def check(files, published=b""):
    """Hold everything to the rules above and to the log already on the website. Returns what the pages are built from.
    Anything wrong, including data of the wrong kind, comes out as Refused."""
    try:
        return examine(files, published, datetime.now(timezone.utc) + SLACK)
    except Refused:
        raise
    except (ArithmeticError, AttributeError, LookupError, RecursionError, TypeError, ValueError) as why:
        raise Refused(f"Refused: malformed data ({type(why).__name__})") from why


def examine(files, published, now):
    log = files["claims.jsonl"]
    need(log.startswith(published), "the log does not continue the published one")
    need(log.count(b"\n") - published.count(b"\n") <= NEW_LIMIT, "too much at once")
    head, last, listed, forecasts, fixes = chain(log)
    _, _, known, settled, _ = chain(published)
    need(moment(last, "log time") <= now, "log time is in the future")
    need(set(files) == {"claims.jsonl", "run.json"} | {name + ".json" for name in listed}, "notes and log disagree")
    notes, made = {}, {name: [] for name in listed}
    for mark, c in forecasts.items():
        need(mark in settled or c["origin"] not in known, "forecast added to an old note")
        made[c["origin"]].append({k: v for k, v in c.items() if k not in RESULT})
    for name, line in listed.items():
        body = files[name + ".json"]
        need(fingerprint(body) == line["sha256"], "note fingerprint: " + name)
        note = standard(body, name)
        if name not in known:  # a note already on the website passed these checks when it arrived, and its fingerprint still matches
            check_note(name, note, list(notes.values()))
            wait = moment(line["logged"], "log time") - moment(note["posted"], "publication time")
            need(timedelta(0) <= wait <= SLACK, "publication time differs from the log: " + name)
            need(exact(made[name]) == exact(topics.forecasts(note)), "forecasts differ from the log: " + name)
        notes[name] = note
    order = list(notes)
    for c in forecasts.values():
        n = due(c, (notes[name] for name in order[order.index(c["origin"]) + 1:])) or {}
        need(exact([c.get("checked"), c.get("actual")]) == exact([n.get("id"), n.get("observed")]), "forecast not scored against the first note due")
    run = standard(files["run.json"], "run.json")
    check_run(run, now)
    return dict(notes=[dict(n, sha256=listed[k]["sha256"]) for k, n in notes.items()], forecasts=list(forecasts.values()), fixes=fixes, head=head, run=run)


def read(repo):
    """Read blobs straight from the commit, so links, hooks and odd file modes never touch the disk."""
    def git(*args):
        return subprocess.run(["git", "-C", str(repo), *args], check=True, stdout=subprocess.PIPE).stdout
    files, total = {}, 0
    with subprocess.Popen(["git", "-C", str(repo), "ls-tree", "-z", "--long", "HEAD"], stdout=subprocess.PIPE) as listing:
        rows = [r for r in listing.stdout.read(1_000_000).split(b"\0") if r]
        need(len(rows) <= COUNT_LIMIT, "too many files")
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
