"""Offline structural + normalised regression checks. Not model evaluations."""
import copy
import importlib.util
import json
import re
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator, FormatChecker, ValidationError

ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/"catch-up"
FIX=ROOT/"tests/catch-up"
def read(path):
    return json.loads(path.read_text())
def check(condition,message):
    if not condition:
        raise ValueError(message)
def validator(name):
    schema=read(SKILL/"references"/name)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema,format_checker=FormatChecker())

def main():
    txt=(SKILL/"SKILL.md").read_text()
    check(txt.startswith("---\n"),"Missing frontmatter")
    _,header,body=txt.split("---\n",2)
    meta=yaml.safe_load(header)
    check(set(meta)=={"name","description"} and meta["name"]=="catch-up" and 0<len(meta["description"])<=1024,"Bad frontmatter")
    check(len(body.splitlines())<500,"Body too long")
    for ref in re.findall(r"\]\(((?:references|scripts)/[^)]+)\)",body):
        check((SKILL/ref).is_file(),f"Missing reference: {ref}")
    check((SKILL/"LICENSE.md").is_file() and (SKILL/"references/upstream-notice.md").is_file(),"Upstream notice absent")
    input_v=validator("input.schema.json")
    handoff_v=validator("handoff.schema.json")
    spec=importlib.util.spec_from_file_location("catchup_reconcile",SKILL/"scripts/reconcile.py")
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    cases=read(FIX/"regressions.json")
    def keyed(rows):
        return {tuple(row[k] for k in module.FIELDS):row for row in rows}
    for case in cases:
        input_v.validate(case["input"])
        actual=module.reconcile(case["input"])
        check(keyed(actual["groups"])==keyed(case["expected"]["groups"]),f"Wrong reconciliation: {case['name']}")
        check(actual["excluded"]==case["expected"]["excluded"],f"Wrong exclusion: {case['name']}")
    handoff=read(FIX/"sample-handoff.json")
    handoff_v.validate(handoff)
    evidence_ids={r["id"] for r in handoff["evidence"]}
    check(len(evidence_ids)==len(handoff["evidence"]),"Duplicate handoff evidence")
    for claim in handoff["claims"]:
        check(set(claim["source_ids"]+claim["superseded_ids"])<=evidence_ids,"Dangling handoff evidence")
    check(any(c["aspect"]=="author-validation" and "95" in c["explanation"] and c["status"]=="REPORTED" for c in handoff["claims"]),"Author-side count missing")
    bad=copy.deepcopy(handoff);bad["execution_authorised"]=True
    try:handoff_v.validate(bad)
    except ValidationError:pass
    else:raise AssertionError("Executing handoff accepted")
    bad=copy.deepcopy(cases[0]["input"]);bad["records"].append(copy.deepcopy(bad["records"][0]))
    try:module.reconcile(bad)
    except ValueError:pass
    else:raise AssertionError("Duplicate evidence accepted")
    bad=copy.deepcopy(cases[0]["input"]);bad["records"][0]["observed_at"]="2026-12-18T11:00:00Z"
    try:module.reconcile(bad)
    except ValueError:pass
    else:raise AssertionError("Impossible event time accepted")
    print(f"PASS: skill frontmatter, references, two schemas; {len(cases)} normalised regressions, one handoff and 3 rejected invalid cases.")

if __name__=="__main__":
    main()
