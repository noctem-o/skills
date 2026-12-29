"""Offline record consistency checks; not an authority or truth verifier."""
import copy
import json
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("design-principles", "project-goals")
REFS = ("decision-protocol.md", "decision-record.schema.json")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text())


def index(entries):
    result = {entry["id"]: entry for entry in entries}
    require(len(result) == len(entries), "Duplicate IDs")
    return result


def check(record, validator):
    validator.validate(record)
    p, g, e, o = (index(record[k]) for k in ("principles", "goals", "evidence", "options"))

    def links(ids, entries):
        require(set(ids) <= entries.keys(), "Dangling reference")
        return [entries[i] for i in ids]

    for ref in [*p.values(), *g.values()]:
        for item in links(ref["authority_evidence_ids"], e):
            require(item["status"] in ("observed", "reported"), "Authority evidence is not sourced")
            require(item["source"]["revision"] is not None, "Authority evidence revision unknown")
            require(item["source"]["scope"] == ref["source"]["scope"], "Authority evidence scope mismatch")
        if ref["status"] == "ratified":
            require(ref["source"]["revision"] is not None, "Ratified reference revision unknown")

    seen = set()
    for baseline in record["baselines"]:
        require(baseline["goal_id"] in g, "Unknown baseline goal")
        key = (baseline["goal_id"], baseline["metric"])
        require(key not in seen, "Duplicate baseline")
        seen.add(key)
        entries = links(baseline["evidence_ids"], e)
        if baseline["status"] != "unknown":
            require(any(item["status"] == baseline["status"] for item in entries), "Baseline lacks matching evidence status")
    for option in o.values():
        links(option["principle_ids"], p)
        links(option["goal_ids"], g)
        links(option["evidence_ids"], e)
    assessment = record["assessment"]
    if assessment["option_id"] is not None:
        require(assessment["option_id"] in o, "Unknown recommended option")
    for entry in links(assessment["run_evidence_ids"], e):
        require(entry["status"] in ("observed", "reported"), "Run evidence is not sourced")
        source = entry["source"]
        require(record["subject"]["revision"] is not None and source["revision"] == record["subject"]["revision"], "Run revision mismatch or unknown")
        require(source["scope"] == record["subject"]["scope"], "Run scope mismatch")


def main():
    for ref in REFS:
        a, b = (ROOT / n / "references" / ref for n in NAMES)
        require(a.read_bytes() == b.read_bytes(), f"Shared reference drift: {ref}")
    schema = read(ROOT / NAMES[0] / "references" / REFS[1])
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    unknown = read(ROOT / "examples/decision-foundations/unknown-baseline.json")
    check(unknown, validator)

    measured = copy.deepcopy(unknown)
    source = {"locator": "synthetic fixture: run-01", "contributor": "fixture author", "revision": "candidate-a", "scope": "offline replay"}
    measured["evidence"].append({"id": "E-02", "proposition": "Baseline measured zero minutes on synthetic input", "status": "observed", "source": source, "limitations": "Synthetic run, not a real experiment."})
    measured["baselines"][0].update(status="observed", value=0, evidence_ids=["E-02"])
    measured["assessment"].update(empirical_outcome="inconclusive", run_evidence_ids=["E-02"])
    check(measured, validator)
    reported = copy.deepcopy(measured)
    reported["evidence"][1]["status"] = "reported"
    reported["baselines"][0]["status"] = "reported"
    check(reported, validator)

    ratified = copy.deepcopy(unknown)
    ratified["evidence"].append({"id": "E-02", "proposition": "Synthetic human ratification of P-01", "status": "reported", "source": source, "limitations": "Synthetic only."})
    ratified["principles"][0].update(status="ratified", source=source, authority_evidence_ids=["E-02"])
    check(ratified, validator)

    cases = [
        ("unknown baseline fabricated zero", unknown, lambda r: r["baselines"][0].update(value=0)),
        ("observed baseline without link", measured, lambda r: r["baselines"][0].update(evidence_ids=[])),
        ("reported promoted to observed", reported, lambda r: r["baselines"][0].update(status="observed")),
        ("dangling baseline goal", unknown, lambda r: r["baselines"][0].update(goal_id="missing")),
        ("duplicate baseline", unknown, lambda r: r["baselines"].append(r["baselines"][0])),
        ("duplicate evidence", measured, lambda r: r["evidence"].append(r["evidence"][0])),
        ("duplicate option", unknown, lambda r: r["options"].append(r["options"][0])),
        ("dangling principle", unknown, lambda r: r["options"][0].update(principle_ids=["missing"])),
        ("dangling evidence", unknown, lambda r: r["options"][0].update(evidence_ids=["missing"])),
        ("dangling goal", unknown, lambda r: r["options"][0].update(goal_ids=["missing"])),
        ("dangling option", unknown, lambda r: r["assessment"].update(option_id="missing")),
        ("false authority", unknown, lambda r: r.update(authority="approved")),
        ("injected approval field", unknown, lambda r: r.update(approved=True)),
        ("invented pass", unknown, lambda r: r["assessment"].update(empirical_outcome="pass")),
        ("not run with result link", measured, lambda r: r["assessment"].update(empirical_outcome="not-run")),
        ("run wrong revision", measured, lambda r: r["subject"].update(revision="candidate-b")),
        ("run unknown revision", measured, lambda r: r["subject"].update(revision=None)),
        ("run wrong scope", measured, lambda r: r["subject"].update(scope="production")),
        ("run inferred", measured, lambda r: r["assessment"].update(run_evidence_ids=["E-01"])),
        ("reported without source", reported, lambda r: r["evidence"][1].update(source=None)),
        ("false ratification", unknown, lambda r: r["principles"][0].update(status="ratified")),
        ("ratification inferred", ratified, lambda r: r["principles"][0].update(authority_evidence_ids=["E-01"])),
        ("ratification unknown revision", ratified, lambda r: r["evidence"][1]["source"].update(revision=None)),
        ("ratification wrong scope", ratified, lambda r: r["principles"][0].update(source={**source, "scope": "production"})),
    ]
    for label, fixture, mutation in cases:
        sample = copy.deepcopy(fixture)
        mutation(sample)
        try:
            check(sample, validator)
        except (ValidationError, ValueError):
            continue
        raise AssertionError(f"Invalid fixture accepted: {label}")
    print(f"PASS: {len(REFS)} identical shared references, 4 positive records, {len(cases)} rejected negative records.")


if __name__ == "__main__":
    main()
