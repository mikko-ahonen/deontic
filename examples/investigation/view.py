#!/usr/bin/env python3
"""Views of a recorded investigation, from the case file alone.

    view.py tree     [CASE] INVESTIGATION   cause tree under each outcome
    view.py timeline [CASE] INVESTIGATION   what happened and what was done
    view.py general  [CASE]                 general sentences and their instances
    view.py list     [CASE]                 the investigations in the file

CASE defaults to incidents.json beside this script. Standard library only;
nothing here evaluates a constraint. The point of the script is the test in
docs/investigation-sample-plan.md step 6: if a view is not something you
would show in place of the postmortem, the record is missing something.
"""
import json
import sys
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
STANDINGS = ("validated", "rejected", "inconclusive", "superseded")
MARK = {"validated": "+", "rejected": "x", "inconclusive": "?", "superseded": "~", None: "."}


def load(path):
    case = json.loads(Path(path).read_text())
    entities = case["world"]["entities"]
    return case, entities, {e["id"]: e for e in entities}


def of_type(entities, kind, investigation=None):
    return [e for e in entities if e["type"] == kind
            and (investigation is None or e["fields"].get("investigation") == investigation)]


def standing(claim):
    return next((t for t in STANDINGS if t in claim.get("tags", [])), None)


def when(fields, prefix="started"):
    """(date, minutes or None) of an occurrence's start or end."""
    date = fields.get(f"{prefix} on")
    clock = fields.get(f"{prefix} at")
    minutes = None
    if clock:
        parts = [int(p) for p in clock.split(":")] + [0, 0]     # HH:MM or HH:MM:SS
        minutes = parts[0] * 60 + parts[1] + parts[2] / 60
    return date, minutes


def stamp(date, minutes):
    if date is None:
        return "(no date)       "
    clock = f"{int(minutes) // 60:02d}:{int(minutes) % 60:02d}" if minutes is not None else "     "
    return f"{date} {clock}"


def wrap(text, indent, width=96):
    return textwrap.fill(text, width=width, initial_indent=indent,
                         subsequent_indent=" " * len(indent))


# --- cause tree ---------------------------------------------------------------


def tree(entities, by_id, investigation):
    claims_by_effect = {}
    for claim in of_type(entities, "causal claim"):
        claims_by_effect.setdefault(claim["fields"]["effect"], []).append(claim)
    support = {}
    for link in of_type(entities, "evidence link"):
        target = link["fields"].get("claim") or link["fields"].get("occurrence")
        counts = support.setdefault(target, {"supports": 0, "refutes": 0})
        if link["fields"]["stance"] in counts:
            counts[link["fields"]["stance"]] += 1
    fixes = {}
    for fix in of_type(entities, "intervention"):
        fixes.setdefault(fix["fields"]["finding"], []).append(fix)

    def describe(occurrence):
        fields = occurrence["fields"]
        date, minutes = when(fields)
        end, _ = when(fields, "ended")
        span = stamp(date, minutes).strip() + (f" to {end}" if end and end != date else "")
        kind = "/".join(t for t in occurrence.get("tags", [])
                        if t in ("event", "state", "omission", "design", "ruled-out"))
        other = fields.get("investigation")
        foreign = f" (from {other})" if other != investigation else ""
        return f"{fields['statement']} [{kind}; {span}]{foreign}"

    def branch(occurrence_id, depth, path):
        for claim in claims_by_effect.get(occurrence_id, []):
            cause = by_id[claim["fields"]["cause"]]
            status = standing(claim)
            counts = support.get(claim["id"], {"supports": 0, "refutes": 0})
            root = " ROOT CAUSE" if "root-cause" in claim.get("tags", []) else ""
            head = (f"{'   ' * depth}{MARK[status]} {status or 'no standing'}{root} "
                    f"[{claim['id']}; evidence +{counts['supports']} -{counts['refutes']}] ")
            print(wrap(head + describe(cause), "", 110).replace("\n", "\n" + "   " * depth + "  "))
            for fix in fixes.get(claim["id"], []):
                f = fix["fields"]
                effect = {True: "effective", False: "NOT effective", None: "not assessed"}[f.get("effective")]
                state = "declined" if "declined" in fix.get("tags", []) else (
                    f"done {f['implemented on']}" if f.get("implemented on") else "decided, not done")
                print(f"{'   ' * depth}    fix: {f['title']} ({state}; {effect})")
            if status == "rejected":
                continue                       # why a rejected cause arose is not part of the explanation
            if cause["id"] in path:
                print(f"{'   ' * (depth + 1)}(cycle: {cause['id']} is already above)")
                continue
            branch(cause["id"], depth + 1, path | {cause["id"]})

    outcomes = [o for o in of_type(entities, "occurrence", investigation) if "outcome" in o.get("tags", [])]
    outcomes.sort(key=lambda o: (when(o["fields"])[0] or "", when(o["fields"])[1] or 0))
    print(f"# {by_id[investigation]['fields']['title']}\n")
    print("+ validated   x rejected   ? inconclusive   ~ superseded\n")
    for outcome in outcomes:
        print(wrap("OUTCOME " + describe(outcome), ""))
        branch(outcome["id"], 1, {outcome["id"]})
        if outcome["id"] not in claims_by_effect:
            print("   (nothing in the record explains this)")
        print()
    questions = [q for q in of_type(entities, "open question", investigation) if not q["fields"].get("answer")]
    if questions:
        print(f"Not known ({len(questions)}):")
        for q in questions:
            print(wrap(q["fields"]["question"], "  - "))


# --- timeline -----------------------------------------------------------------


def timeline(entities, by_id, investigation):
    rows = []                                           # (date, minutes, order, kind, text)
    for occurrence in of_type(entities, "occurrence", investigation):
        fields, tags = occurrence["fields"], occurrence.get("tags", [])
        if "ruled-out" in tags:
            continue
        date, minutes = when(fields)
        if date is None:
            rows.append(("9999-99-99", None, 0, "undated", fields["statement"]))
            continue
        kind = "OUTCOME" if "outcome" in tags else ("design" if "design" in tags else
                                                    "absent" if "omission" in tags else "")
        rows.append((date, minutes, 0, kind, fields["statement"]))
        end, end_minutes = when(fields, "ended")
        if end and (end, end_minutes) != (date, minutes):
            rows.append((end, end_minutes, 2, "ends", fields["statement"].split(". ")[0].rstrip(".") + "."))
    for fix in of_type(entities, "intervention"):
        fields = fix["fields"]
        finding = by_id.get(fields["finding"])
        if not finding or finding["fields"].get("investigation") != investigation:
            continue
        if "declined" in fix.get("tags", []):
            rows.append((fields["decided on"], None, 1, "declined", fields["title"]))
            continue
        done = fields.get("implemented on")
        if done:
            decided = fields["decided on"]
            note = f" (decided {decided})" if decided != done else ""
            rows.append((done, None, 1, "did", fields["title"] + note))
        else:
            rows.append((fields["decided on"], None, 1, "decided", fields["title"] + " (not done)"))
        if fields.get("assessed on"):
            verdict = {True: "worked", False: "did not work"}.get(fields.get("effective"), "assessed")
            rows.append((fields["assessed on"], None, 3, "checked",
                         f"{fields['title']}: {verdict}" + (f"; {fields['effect']}" if fields.get("effect") else "")))
    # within a day: timed rows in clock order, then untimed ones in the order above
    rows.sort(key=lambda r: (r[0], r[1] is None, r[1] or 0, r[2]))
    print(f"# {by_id[investigation]['fields']['title']}\n")
    last = None
    for date, minutes, _, kind, text in rows:
        if date == "9999-99-99":
            if last != date:
                print("\nNo date in the record:")
            print(wrap(text, "  - "))
        else:
            head = stamp(date, minutes) if date != last or minutes is not None else " " * 16
            print(wrap(text, f"{head}  {kind:8} "))
        last = date
    untimed = sum(1 for r in rows if r[1] is None and r[0] != "9999-99-99" and r[3] in ("", "OUTCOME"))
    print(f"\n{len(rows)} rows; {untimed} occurrences have a date and no time of day, so their order "
          "within the day is the file's, not the day's.")


# --- general sentences --------------------------------------------------------


def general(entities, by_id, path):
    """Instances of each general sentence, derived from the record, against the stored lists."""
    sentences = json.loads(path.read_text())["sentences"]
    applications = {f["fields"]["application"] for f in of_type(entities, "intervention")
                    if f["fields"].get("application")}

    def members(term):
        if term == "Applied Change":
            return applications
        tag = {"Unapplied Change": "unapplied-change", "Blind Alert": "blind-alert",
               "Late Detection": "late-detection", "Unattended Alert": "unattended-alert",
               "Outcome": "outcome"}[term]
        return {o["id"] for o in of_type(entities, "occurrence") if tag in o.get("tags", [])}

    agree = True
    for sentence in sentences:
        causes, effects = members(sentence["cause"]), members(sentence["effect"])
        found = {"validated": [], "rejected": [], "other": []}
        for claim in of_type(entities, "causal claim"):
            if claim["fields"]["cause"] in causes and claim["fields"]["effect"] in effects:
                status = standing(claim)
                found[status if status in found else "other"].append(claim["id"])
        print(sentence["source"])
        for label, key, stored in (("instances", "validated", "instances"),
                                   ("counter-instances", "rejected", "counter_instances"),
                                   ("proposed, not judged", "other", "proposed")):
            derived, kept = sorted(found[key]), sorted(sentence[stored])
            same = derived == kept
            agree &= same
            print(f"  {label:22} {len(derived):2}  {', '.join(derived) or '-'}"
                  + ("" if same else f"   STORED LIST DIFFERS: {', '.join(kept) or '-'}"))
        investigations = sorted({by_id[c]["fields"]["investigation"] for c in found["validated"]})
        print(f"  {'in investigations':22} {len(investigations):2}  {', '.join(investigations) or '-'}\n")
    return agree


def main(argv):
    if len(argv) < 2 or argv[1] not in ("tree", "timeline", "general", "list"):
        print(__doc__)
        return 2
    rest = argv[2:]
    path = HERE / "incidents.json"
    if rest and rest[0].endswith(".json"):
        path, rest = Path(rest[0]), rest[1:]
    _, entities, by_id = load(path)
    if argv[1] == "list":
        for inv in of_type(entities, "investigation"):
            print(f"{inv['id']:20} {inv['fields']['status']:8} {inv['fields']['title']}")
        return 0
    if argv[1] == "general":
        return 0 if general(entities, by_id, path.parent / "general-claims.json") else 1
    if not rest or rest[0] not in by_id:
        print("name an investigation; `view.py list` shows them", file=sys.stderr)
        return 2
    (tree if argv[1] == "tree" else timeline)(entities, by_id, rest[0])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
