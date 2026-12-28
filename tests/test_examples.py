"""The investigation example is data written against the unmodified language;
these tests keep it honest. They check that the dictionary loads and matches
the schema, that every constraint parses and resolves in the strict setting,
that the recorded investigation uses only what the dictionary declares, and
that the gaps docs/investigation.md reports are still gaps.

Nothing here evaluates: the constructed case's expected outcomes are
hand-derived, and the real one gives none.
"""

import json
from pathlib import Path

import pytest

import deontic
from deontic import errors
from deontic.resolve import Scope

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "investigation"
DICTIONARY = json.loads((EXAMPLE / "dictionary.json").read_text())
PROFILE = json.loads((EXAMPLE / "profile.json").read_text())
CASES = [pytest.param(json.loads((EXAMPLE / name).read_text()), id=name.removesuffix(".json"))
         for name in ("onboarding-217.json", "incidents.json")]


def scope_and_lexicon():
    lexicon = deontic.load(DICTIONARY)
    scope = Scope()
    for s in DICTIONARY["definitions"]:
        deontic.resolve(deontic.parse(s, strictness="strict"), lexicon, scope, strictness="strict")
    return lexicon, scope


def test_dictionary_and_profile_match_their_schemas():
    jsonschema = pytest.importorskip("jsonschema")
    for data, schema in ((DICTIONARY, "dictionary.schema.json"), (PROFILE, "profile.schema.json")):
        jsonschema.validate(data, json.loads((ROOT / "conformance" / schema).read_text()))


def test_profile_pins_the_dictionary():
    assert PROFILE["dictionaries"] == [{"name": DICTIONARY["name"], "version": DICTIONARY["version"]}]
    ids = [c["id"] for c in PROFILE["constraints"]]
    assert len(ids) == len(set(ids))
    for c in PROFILE["constraints"]:
        assert set(c.get("groups", [])) <= set(PROFILE["groups"])


@pytest.mark.parametrize("constraint", [pytest.param(c, id=c["id"]) for c in PROFILE["constraints"]])
def test_constraint_is_formal_and_resolves(constraint):
    lexicon, scope = scope_and_lexicon()
    ast = deontic.parse(constraint["source"], strictness="strict")
    assert ast["shape"] not in ("pre_formal", "unconscious")
    deontic.resolve(ast, lexicon, scope, strictness="strict")


@pytest.mark.parametrize("CASE", CASES)
def test_case_sentences_are_the_profile_constraints(CASE):
    assert CASE["sentences"] == [c["source"] for c in PROFILE["constraints"]]
    assert CASE["lexicon"] == DICTIONARY["name"] and CASE["profile"] == PROFILE["name"]
    assert set(CASE["parameters"]) <= set(PROFILE["parameters"])
    if "outcomes" in CASE:   # hand-derived for the constructed case; absent for the real one
        assert [o["sentence"] for o in CASE["outcomes"]] == list(range(len(CASE["sentences"])))


@pytest.mark.parametrize("CASE", CASES)
def test_world_uses_only_what_the_dictionary_declares(CASE):
    types = DICTIONARY["types"]
    by_id = {}
    for e in CASE["world"]["entities"]:
        assert set(e) <= {"id", "type", "tags", "fields"}
        assert e["id"] not in by_id, f"duplicate id {e['id']}"
        by_id[e["id"]] = e
    for e in by_id.values():
        t = types[e["type"]]
        tags = {x if isinstance(x, str) else x["name"] for x in t.get("tags", [])}
        assert set(e.get("tags", [])) <= tags, (e["id"], e.get("tags"))
        assert set(e["fields"]) <= set(t["fields"]), (e["id"], set(e["fields"]) - set(t["fields"]))
        for name, decl in t["fields"].items():
            decl = decl if isinstance(decl, dict) else {"kind": decl}
            if name not in e["fields"]:
                assert decl.get("optional"), f"{e['id']} lacks required field {name!r}"
                continue
            v = e["fields"][name]
            if decl["kind"] == "reference":
                assert by_id[v]["type"] == decl["to"], f"{e['id']}.{name} points at a {by_id[v]['type']}"
            if "values" in decl:
                assert v in decl["values"], f"{e['id']}.{name} = {v!r}"
    for a in CASE["world"]["attestations"]:
        assert a["subject"] in by_id and a["attester"] in DICTIONARY["attesters"]
        if "confidence" in a:
            assert a["claim"] in DICTIONARY["attesters"][a["attester"]]["rubrics"]
    for o in CASE.get("outcomes", []):
        assert set(o.get("offenders", [])) <= set(by_id)


@pytest.mark.parametrize("CASE", CASES)
def test_every_evidence_link_has_exactly_one_target(CASE):
    for e in CASE["world"]["entities"]:
        if e["type"] == "evidence link":
            assert ("occurrence" in e["fields"]) != ("claim" in e["fields"]), e["id"]


# --- what the language cannot say, as docs/investigation.md reports it -------------------

GAPS = {
    "cause-precedes-effect": "No $causal claim$ where cause's started on is after effect's started on may @exist@.",
    "attestation-without-window": "Every $Validated Claim$ must be attested by an $Investigation Lead$ claiming \"validated\".",
    "type-level-causal-sentence": "$$Unassigned approvers$$ @contribute to@ $$onboarding delays$$.",
}


@pytest.mark.parametrize("source", [pytest.param(s, id=k) for k, s in GAPS.items()])
def test_reported_gap_is_still_a_gap(source):
    """If one of these starts parsing, the document's list is out of date."""
    with pytest.raises(errors.DeonticError):
        deontic.parse(source, strictness="strict")


def test_ground_descriptive_statement_is_prose_to_the_language():
    assert deontic.parse("Onboarding request 217 had no assigned approver.")["shape"] == "unconscious"


# --- the infra lexicon: the incidents' causes as constraints -----------------------------

INFRA = ROOT / "examples" / "infra"
INFRA_DICTIONARY = json.loads((INFRA / "dictionary.json").read_text())
INFRA_PROFILE = json.loads((INFRA / "profile.json").read_text())
COVERAGE = json.loads((INFRA / "coverage.json").read_text())
INCIDENTS = json.loads((EXAMPLE / "incidents.json").read_text())


def test_infra_dictionary_and_profile_match_their_schemas():
    jsonschema = pytest.importorskip("jsonschema")
    for data, schema in ((INFRA_DICTIONARY, "dictionary.schema.json"), (INFRA_PROFILE, "profile.schema.json")):
        jsonschema.validate(data, json.loads((ROOT / "conformance" / schema).read_text()))


@pytest.mark.parametrize("constraint", [pytest.param(c, id=c["id"]) for c in INFRA_PROFILE["constraints"]])
def test_infra_constraint_is_formal_and_resolves(constraint):
    lexicon = deontic.load(INFRA_DICTIONARY)
    scope = Scope()
    for s in INFRA_DICTIONARY["definitions"]:
        deontic.resolve(deontic.parse(s, strictness="strict"), lexicon, scope, strictness="strict")
    ast = deontic.parse(constraint["source"], strictness="strict")
    assert ast["shape"] not in ("pre_formal", "unconscious")
    deontic.resolve(ast, lexicon, scope, strictness="strict")
    assert set(constraint["groups"]) <= set(INFRA_PROFILE["groups"])


def test_coverage_classifies_every_claim_once():
    claims = [e["id"] for e in INCIDENTS["world"]["entities"] if e["type"] == "causal claim"]
    assert [r["claim"] for r in COVERAGE["claims"]] == claims
    constraints = {c["id"] for c in INFRA_PROFILE["constraints"]}
    for r in COVERAGE["claims"]:
        assert ("constraint" in r) == r["class"].startswith("constraint"), r["claim"]
        assert r.get("constraint", next(iter(constraints))) in constraints


def test_hypotheses_name_constraints_of_the_infra_profile():
    constraints = {c["id"]: c for c in INFRA_PROFILE["constraints"]}
    policy = f"{INFRA_PROFILE['name']} {INFRA_PROFILE['version']}"
    hypotheses = [e["fields"] for e in INCIDENTS["world"]["entities"] if e["type"] == "hypothesis"]
    assert hypotheses
    for h in hypotheses:
        assert h["policy"] == policy and h["constraint"] in constraints
        assert h["kind"] in constraints[h["constraint"]]["groups"] or "outcome" in constraints[h["constraint"]]["groups"]
        assert ("lead days" in h) <= ("since" in h)


# --- outcome history: a proposed format, one case ----------------------------------------

HISTORY = json.loads((ROOT / "examples" / "infra" / "history" / "disk-september.json").read_text())


def test_history_case_sentences_resolve_and_use_the_dictionary():
    lexicon = deontic.load(INFRA_DICTIONARY)
    scope = Scope()
    for s in INFRA_DICTIONARY["definitions"]:
        deontic.resolve(deontic.parse(s, strictness="strict"), lexicon, scope, strictness="strict")
    for s in HISTORY["sentences"]:
        deontic.resolve(deontic.parse(s, strictness="strict"), lexicon, scope, strictness="strict")
    for entity in HISTORY["world"]["entities"]:
        declared = INFRA_DICTIONARY["types"][entity["type"]]["fields"]
        assert set(entity["fields"]) <= set(declared), entity["id"]
        assert set(entity) <= {"id", "type", "tags", "fields", "from", "until"}


def test_history_intervals_tile_the_range_and_do_not_repeat():
    from datetime import date, timedelta
    assert [h["sentence"] for h in HISTORY["history"]] == list(range(len(HISTORY["sentences"])))
    for h in HISTORY["history"]:
        expected = date.fromisoformat(HISTORY["from"])
        previous = None
        for interval in h["intervals"]:
            assert date.fromisoformat(interval["from"]) == expected
            assert interval["from"] <= interval["to"]
            assert interval["outcome"] in ("satisfied", "violated", "skipped")
            rest = {k: v for k, v in interval.items() if k not in ("from", "to")}
            assert rest != previous, "equal neighbours are one interval"
            previous = rest
            expected = date.fromisoformat(interval["to"]) + timedelta(days=1)
        assert expected == date.fromisoformat(HISTORY["to"]) + timedelta(days=1)
