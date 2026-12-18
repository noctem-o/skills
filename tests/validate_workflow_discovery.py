"""Offline structure and selected semantic invariants, not model behavioural tests."""
import copy
import json
import re
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker, ValidationError

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "workflow-discovery"
SCHEMA = json.loads((SKILL / "references/report.schema.json").read_text())
Draft202012Validator.check_schema(SCHEMA)
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def verify(report):
    VALIDATOR.validate(report)
    ev = {e["id"]: e for e in report["evidence"]}
    require(len(ev) == len(report["evidence"]), "duplicate evidence IDs")
    recs = report["recommendations"]
    require(len({r["id"] for r in recs}) == len(recs), "duplicate candidate IDs")
    for r in recs:
        refs = r["evidence_ids"] + r["counterevidence_ids"] + r["evaluation_evidence_ids"]
        require(set(refs) <= ev.keys(), "unresolved evidence reference")
        require(not set(r["evidence_ids"]) & set(r["counterevidence_ids"]), "same evidence on both sides")
        direct = [ev[i] for i in r["evidence_ids"] if ev[i]["kind"] in ("direct-user", "direct-result")]
        if r["confidence"] == "supported":
            require(
                (r["basis"] == "recurrence" and len({e["episode_id"] for e in direct}) >= 2)
                or (r["basis"] == "explicit-instruction" and any(e["kind"] == "direct-user" for e in direct)),
                "supported pattern requires distinct direct episodes or explicit user direction",
            )
        if r["confidence"] == "conflicted":
            require(bool(r["counterevidence_ids"]), "conflict needs counterevidence")
        if r["route"] in ("new-skill", "revise-skill", "reuse-skill"):
            require(bool(r["triggers"] and r["non_triggers"]), "skill candidate needs triggers and non-triggers")
        if r["evaluation"] == "supported":
            require(report["mode"] == "evaluate", "effectiveness claim outside evaluation")
            require(bool(r["evaluation_evidence_ids"]), "effectiveness evidence absent")
            require(any(ev[i]["kind"] == "direct-result" for i in r["evaluation_evidence_ids"]), "no direct outcome")
        if r["evaluation"] == "proposed":
            require(not r["evaluation_evidence_ids"], "untested candidate claims results")

def main():
    content = (SKILL / "SKILL.md").read_text()
    meta = yaml.safe_load(content.split("---", 2)[1])
    require(meta["name"] == SKILL.name and 0 < len(meta["description"]) <= 1024, "invalid metadata")
    require(len(content.splitlines()) < 500, "skill too long")
    for path in re.findall(r"\]\((references/[^)]+)\)", content):
        require((SKILL / path).is_file(), f"missing reference: {path}")
    report = json.loads((ROOT / "tests/workflow-discovery/sample-report.json").read_text())
    verify(report)
    negative = [
        lambda x: x.update(authority="execute"),
        lambda x: x["evidence"][1].update(episode_id="p1"),
        lambda x: x["evidence"][1].update(kind="summary"),
        lambda x: x["recommendations"][0].update(evidence_ids=["e999"]),
        lambda x: x["recommendations"][0].update(route="new-skill"),
        lambda x: x["recommendations"][0].update(evaluation="supported"),
        lambda x: x["recommendations"][0].update(confidence="conflicted"),
        lambda x: x["recommendations"][0].update(counterevidence_ids=["e1"]),
    ]
    for mutate in negative:
        duplicate = copy.deepcopy(report)
        mutate(duplicate)
        try:
            verify(duplicate)
        except (ValidationError, ValueError):
            continue
        raise AssertionError("negative fixture unexpectedly passed")
    empty = copy.deepcopy(report)
    empty.update(evidence=[], recommendations=[], limitations=["No relevant history available."])
    verify(empty)
    print(f"PASS: metadata, references, report schema, 2 valid reports, {len(negative)} rejection cases")

if __name__ == "__main__":
    main()
