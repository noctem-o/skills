#!/usr/bin/env python3
"""Conservative reconciliation of supplied normalised JSON. Reads stdin, emits JSON.
No I/O other than stdin/stdout; no source fetching, execution or authorisation."""
import json
import sys
from datetime import datetime
from collections import defaultdict

FIELDS = ("subject", "revision", "scope", "aspect")
ASPECTS = {"proposal","implementation","publication","author-validation","independent-audit","acceptance","decision","constraint","blocker"}
BASIS = {"OBSERVED","REPORTED","INFERRED"}
ROLES = {"repository","author","independent-auditor","acceptance-authority","decision-authority","other"}
PROGRESS = {"local-only":0,"published":1,"merged":2}

def timestamp(value):
    if value is None:
        return None
    if not isinstance(value,str) or not value.endswith("Z"):
        raise ValueError("Timestamp must be UTC ISO-8601 with Z")
    return datetime.fromisoformat(value[:-1]+"+00:00")

def key(row):
    result = tuple(row[k] for k in FIELDS)
    if any(not isinstance(row[k],str) or not row[k] for k in ("subject","scope","aspect")):
        raise ValueError("Invalid observation identity")
    if row["aspect"] not in ASPECTS or (row["revision"] is not None and (not isinstance(row["revision"],str) or not row["revision"])):
        raise ValueError("Invalid aspect/revision")
    return result

def eligible(row):
    role = row["source"]["role"]
    a = row["aspect"]
    # A role is a normaliser's assertion; helper cannot verify that assertion.
    if a == "acceptance":
        return role == "acceptance-authority" and row["basis"] == "OBSERVED"
    if a == "independent-audit":
        return role == "independent-auditor" and row["basis"] in {"OBSERVED","REPORTED"}
    if a == "author-validation":
        return role == "author" and row["basis"] in {"OBSERVED","REPORTED"}
    if a == "publication" and row["basis"] == "OBSERVED":
        return role == "repository"
    return True

def reconcile(case):
    if case["schema_version"] != "1.0.0":
        raise ValueError("Unsupported input version")
    cutoff=timestamp(case["as_of"])
    if cutoff is None:
        raise ValueError("Missing as-of")
    groups=defaultdict(list); excluded={}; seen=set()
    for r in case["records"]:
        if not isinstance(r["id"],str) or not r["id"] or r["id"] in seen:
            raise ValueError("Missing or duplicate ID")
        seen.add(r["id"])
        k=key(r)
        if r["basis"] not in BASIS or r["source"]["role"] not in ROLES or not r["source"]["locator"] or not isinstance(r["value"],str) or not r["value"]:
            raise ValueError("Invalid basis/source/value")
        obs,rec=timestamp(r["observed_at"]),timestamp(r["recorded_at"])
        if obs is not None and rec is not None and obs>rec:
            raise ValueError("Observation after recording")
        if obs is None or rec is None:
            excluded[r["id"]]="unknown time"
            continue
        if obs>cutoff or rec>cutoff:
            excluded[r["id"]]="after as-of"
            continue
        if not eligible(r):
            excluded[r["id"]]="source role/basis cannot establish aspect"
            continue
        if k[1] is None:
            excluded[r["id"]]="unknown revision; not joinable"
            continue
        groups[k].append(r)
    for required in case["required"]:
        groups.setdefault(key(required),[])
    results=[]
    for k,rows in sorted(groups.items(),key=lambda pair:tuple(x or "" for x in pair[0])):
        ordered=sorted(rows,key=lambda r:(timestamp(r["observed_at"]),timestamp(r["recorded_at"]),r["id"]))
        superseded=set()
        # Only strict forward publication progress can be auto-reconciled.
        # A later receipt must be newer than the weaker assertion; no inferred reverts.
        if k[3]=="publication":
            for newer in ordered:
                if newer["basis"]!="OBSERVED" or newer["source"]["role"]!="repository" or newer["value"] not in PROGRESS:
                    continue
                for older in ordered:
                    if (older["value"] in PROGRESS and PROGRESS[newer["value"]]>PROGRESS[older["value"]]
                        and timestamp(newer["observed_at"])>timestamp(older["observed_at"])):
                        superseded.add(older["id"])
        remaining=[r for r in ordered if r["id"] not in superseded]
        values={r["value"] for r in remaining}
        if not remaining:
            status,value="UNKNOWN",None
        elif len(values)>1:
            status,value="CONFLICTED",None
        else:
            status=max((r["basis"] for r in remaining),key=["INFERRED","REPORTED","OBSERVED"].index)
            value=next(iter(values))
        results.append({**dict(zip(FIELDS,k)), "status":status,"value":value,
            "source_ids":[r["id"] for r in remaining],
            "superseded_ids":sorted(superseded)})
    return {"as_of":case["as_of"],"groups":results,"excluded":dict(sorted(excluded.items()))}

if __name__=="__main__":
    try:
        print(json.dumps(reconcile(json.load(sys.stdin)),indent=2))
    except (ValueError,KeyError,TypeError) as exc:
        print(f"Invalid normalised case: {exc}",file=sys.stderr)
        sys.exit(2)
