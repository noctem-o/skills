"""Offline structural and semantic checks; no writes or network."""
import copy
import json
import re
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator, FormatChecker, ValidationError

ROOT = Path(__file__).resolve().parents[1]
SHARED_SKILLS = ("interesting-things", "teach-me")
SKILLS = (*SHARED_SKILLS, "catch-up", "workflow-discovery", "touch-base", "research-to-experiment", "independent-research-review", "design-principles", "project-goals")
def read(path):
    return json.loads((ROOT / path).read_text())

def verify(condition, message):
    if not condition:
        raise ValueError(message)

def unique(values, context):
    values = list(values)
    verify(len(values) == len(set(values)), f"Duplicate {context}")

def schema_for(path):
    schema = read(path)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())

state_schema = schema_for("teach-me/references/learning-state.schema.json")
report_schema = schema_for("interesting-things/references/discovery-report.schema.json")

def state_check(state):
    state_schema.validate(state)
    topics = {t["id"]: t for t in state["topics"]}
    unique((t["id"] for t in state["topics"]), "topic IDs")
    comps = [c for t in topics.values() for c in t["competencies"]]
    unique((c["id"] for c in comps), "competency IDs")
    unique((e["id"] for c in comps for e in c["evidence"]), "evidence IDs")
    index = {c["id"]: c for c in comps}
    for c in comps:
        for parent in c["prerequisites"]:
            verify(parent in index, "Dangling prerequisite")
        entries = {e["id"]: e for e in c["evidence"]}
        verify(set(c["level_evidence_ids"]) <= entries.keys(), "Dangling level evidence")
        level = c["confirmed_level"]
        if level is None:
            verify(not c["level_evidence_ids"], "Unassessed competency has confirmed evidence links")
            continue
        verify(c["level_rationale"], "Confirmed level lacks rationale")
        chosen = [entries[k] for k in c["level_evidence_ids"]]
        relevant = [e for e in chosen if e["assessed_level"] == level and e["source"] in ("learner-response", "learner-artifact", "unfamiliarity-statement")]
        if level == 0:
            relevant = [e for e in relevant if e["kind"] == "diagnostic" and e["source"] in ("learner-response", "unfamiliarity-statement")]
            verify(len({e["prompt"] for e in relevant}) >= 2 and any(e["source"]=="unfamiliarity-statement" or e["outcome"]=="fail" for e in relevant), "Level zero requires positive diagnostic evidence of unfamiliarity")
        else:
            passed = [e for e in relevant if e["outcome"] == "pass" and e["source"] != "unfamiliarity-statement"]
            verify(len({e["prompt"] for e in passed}) >= 2, "Insufficient distinct assessment prompts")
            verify(any(e["assistance"]=="none" and e["delayed_retrieval"] for e in passed), "No independent spaced recall")
            if level >= 4:
                independent = [e for e in passed if e["assistance"]=="none"]
                verify(len({e["prompt"] for e in independent}) >= 2, "Insufficient independent checks")
                verify(any(e["kind"] in ("transfer","edge-case") for e in independent), "No transfer or edge-case check")
                if level == 5:
                    verify(any(e["kind"]=="edge-case" for e in independent) and any(e["kind"]=="teaching" for e in independent), "Level five requires edge-case and teaching checks")
    seen, active = set(), set()
    def walk(key):
        verify(key not in active, "Prerequisite cycle")
        if key in seen:
            return
        active.add(key)
        for parent in index[key]["prerequisites"]:
            walk(parent)
        active.remove(key)
        seen.add(key)
    for key in index:
        walk(key)
    unique((h["key"] for h in state["discovery_history"]), "discovery keys")
    for h in state["discovery_history"]:
        verify(h["first_seen"]<=h["last_seen"], "Reversed discovery dates")
    session = state["active_session"]
    if session:
        verify(session["topic_id"] in topics,"Unknown session topic")
        verify(session["focus_id"] is None or session["focus_id"] in {c["id"] for c in topics[session["topic_id"]]["competencies"]}, "Invalid focus")

def report_check(report):
    report_schema.validate(report)
    items=report["items"]
    unique((x["id"] for x in items), "discovery IDs")
    unique((x["key"] for x in items), "canonical keys")
    verify([x["rank"] for x in items] == list(range(1,len(items)+1)), "Non-contiguous ranks")
    for item in items:
        for c in item["claims"]:
            verify(all(i<len(item["sources"]) for i in c["source_indices"]), "Invalid source index")
            if c["label"] in ("ESTABLISHED","REPORTED"):
                verify(bool(c["source_indices"]), "Evidence claim missing source")

def main():
    for skill in SKILLS:
        path=ROOT/skill/"SKILL.md"
        txt=path.read_text()
        verify(txt.startswith("---\n"),f"{skill}: missing frontmatter")
        _,header,body=txt.split("---\n",2)
        meta=yaml.safe_load(header)
        verify(set(meta)=={"name","description"} and meta["name"]==skill and isinstance(meta["description"],str) and 0<len(meta["description"])<=1024,"Invalid frontmatter")
        verify(len(body.splitlines())<500,"Skill exceeds line guidance")
        for target in re.findall(r"\]\((references/[^)]+)\)",body):
            verify((path.parent/target).is_file(),f"Missing reference {target}")
    for shared in ("research-profile.md","state-protocol.md","learning-state.schema.json"):
        verify((ROOT/SHARED_SKILLS[0]/"references"/shared).read_bytes()==(ROOT/SHARED_SKILLS[1]/"references"/shared).read_bytes(),f"Inconsistent shared {shared}")
    empty=read("examples/empty-state.json")
    sample=read("examples/sample-state.json")
    report=read("examples/sample-discovery.json")
    state_check(empty); state_check(sample); report_check(report)
    cases=[]
    def mutated(fn):
        val=copy.deepcopy(sample); fn(val); return val
    cases.append(mutated(lambda s:s["topics"][0]["competencies"][0].update(confirmed_level=9)))
    cases.append(mutated(lambda s:s["topics"][0]["competencies"][0].update(prerequisites=["fp-oracles"])))
    cases.append(mutated(lambda s:s["topics"][0]["competencies"][0].update(level_evidence_ids=["missing"])))
    cases.append(mutated(lambda s:s["topics"][0]["competencies"][0]["evidence"][1].update(assistance="hint")))
    cases.append(mutated(lambda s:s["active_session"].update(focus_id="absent")))
    cases.append(mutated(lambda s:s["topics"][0]["competencies"][0]["evidence"][1].update(source="tutor-generated")))
    for val in cases:
        try:
            state_check(val)
        except (ValidationError, ValueError):
            continue
        raise AssertionError("Invalid state accepted")
    bad=copy.deepcopy(report); bad["items"][0]["claims"][0]["source_indices"]=[999]
    try: report_check(bad)
    except (ValidationError,ValueError): pass
    else: raise AssertionError("Invalid discovery accepted")
    print(f"PASS: {len(SKILLS)} skill definitions, 3 identical shared references, 2 schemas, 3 example documents, {len(cases)+1} rejected negative fixtures.")
if __name__=="__main__":
    main()
