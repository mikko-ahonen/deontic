"""The recorded investigations can be read back: the view script runs over
every investigation, the general sentences' stored instance lists are what
the record derives, and the stored outcomes are about this profile and this
world. Nothing here evaluates; the outcomes file is written by the private
evaluator and says which world it was computed from.
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

EXAMPLE = Path(__file__).resolve().parent.parent / "examples" / "investigation"
VIEW = EXAMPLE / "view.py"
CASE = json.loads((EXAMPLE / "incidents.json").read_text())
ENTITIES = {e["id"]: e for e in CASE["world"]["entities"]}
INVESTIGATIONS = [i for i, e in ENTITIES.items() if e["type"] == "investigation"]


def run(*args):
    return subprocess.run([sys.executable, str(VIEW), *args], capture_output=True, text=True)


@pytest.mark.parametrize("view", ["tree", "timeline"])
@pytest.mark.parametrize("investigation", INVESTIGATIONS)
def test_view_prints_every_investigation(view, investigation):
    result = run(view, investigation)
    assert result.returncode == 0, result.stderr
    assert ENTITIES[investigation]["fields"]["title"] in result.stdout


def test_tree_shows_every_outcome_and_every_claim_on_it():
    for investigation in INVESTIGATIONS:
        out = run("tree", investigation).stdout
        outcomes = [e for e in ENTITIES.values() if e["type"] == "occurrence"
                    and e["fields"]["investigation"] == investigation and "outcome" in e.get("tags", [])]
        assert out.count("OUTCOME ") == len(outcomes)
        for claim in ENTITIES.values():
            if claim["type"] == "causal claim" and claim["fields"]["effect"] in {o["id"] for o in outcomes}:
                assert f"[{claim['id']};" in out


def test_general_sentences_list_what_the_record_derives():
    result = run("general")
    assert result.returncode == 0, result.stdout
    assert "STORED LIST DIFFERS" not in result.stdout


def test_stored_outcomes_are_about_this_profile_and_world():
    stored = json.loads((EXAMPLE / "incidents.outcomes.json").read_text())
    profile = json.loads((EXAMPLE / "profile.json").read_text())
    assert stored["profile"] == f"{profile['name']} {profile['version']}"
    assert [o["constraint"] for o in stored["outcomes"]] == [c["id"] for c in profile["constraints"]]
    for outcome in stored["outcomes"]:
        assert outcome["outcome"] in ("satisfied", "violated", "skipped")
        assert (outcome["outcome"] == "violated") == bool(outcome["offenders"])
        # an offender no longer in the world means the file is stale, whatever its digest says
        assert set(outcome["offenders"]) <= set(ENTITIES), outcome["constraint"]
