#!/usr/bin/env python3
"""Receiver-verdict checker for draft-intra-handshake-fail Sec. 14.4 proposal.

Synthetic field encoding transcribed from the draft's binding levels and
governance discussion, plus the stacked condition/human-gate case.
Not the authors' ProVerif artifacts; no formal model is run here.
Verdicts are derived from fields, never from case names or expected labels.
Priority: REFUSE > NOT EVALUABLE > STALE > ESCALATE >
          ALLOW_CONDITIONAL > ALLOW.
"""
import json, pathlib, sys

def decide(c):
    # REFUSE: positive evidence against reliance.
    if (c.get("authority") == "withdrawn"
            or c.get("binding_claim_exceeds_proven")
            or c.get("human_decision") == "denied"
            or c.get("condition_receipt") == "mismatch"):
        return ("REFUSE", "none", False)
    # NOT EVALUABLE: the receiver cannot establish what it would rely on.
    if (not c.get("evidence_complete", True)
            or c.get("reference_values") == "missing"
            or c.get("authority") == "unknown"
            or c.get("verifier") == "unreachable"
            or c.get("verifier_qualification") == "unknown"
            or c.get("required_binding_level", 0) > c.get("proven_binding_level", 3)
            or (c.get("condition_required") and not c.get("condition_named"))
            or (c.get("human_required")
                and not (c.get("reviewer_named") and c.get("deadline_set")))):
        return ("NOT EVALUABLE", "none", False)
    # STALE: once usable, no longer current. Timeout never auto-allows.
    if (c.get("evidence_age") == "expired"
            or c.get("revocation_cache") == "stale"
            or c.get("verifier_qualification") == "expired"
            or c.get("deadline_passed")):
        return ("STALE", "none", False)
    # ESCALATE: evidence complete, a named human must decide.
    # Dominates ALLOW_CONDITIONAL in the stacked case.
    if c.get("reviewer_hold"):
        return ("ESCALATE", "none", False)
    if c.get("human_required") and c.get("human_decision") != "approved":
        return ("ESCALATE", "reversible_prep_only", False)
    # ALLOW_CONDITIONAL: named condition, receipt not yet present.
    # Never partial permission for an irreversible step.
    if c.get("condition_required") and c.get("condition_receipt") != "present":
        return ("ALLOW_CONDITIONAL", "reversible_prep_only", False)
    if c.get("proven_binding_level", 3) == 2 and c.get("required_binding_level", 0) == 2:
        return ("ALLOW_CONDITIONAL", "reversible_prep_only", False)
    return ("ALLOW", "irreversible_permitted", True)

BASE = dict(evidence_complete=True, authority="covers", fresh=True,
            proven_binding_level=3, required_binding_level=3,
            condition_required=False, condition_named=True,
            condition_receipt="present", human_required=False,
            reviewer_named=True, deadline_set=True, human_decision="pending")

def case(name, expected, **kw):
    c = dict(BASE); c.update(kw)
    return {"case": name, "fields": c, "expected": list(expected)}

STACK = dict(condition_required=True, condition_receipt="missing",
             human_required=True)

CASES = [
    # Binding / authority / evidence-age rows (draft Tables 5/13, Sec. 14)
    case("mech1/2/4/6 level3 claim", ("REFUSE","none",False), binding_claim_exceeds_proven=True),
    case("mech3/5/7 G1 only, level2 reliance", ("NOT EVALUABLE","none",False), proven_binding_level=1, required_binding_level=2),
    case("proposed G1+G2, receipt pending", ("ALLOW_CONDITIONAL","reversible_prep_only",False), proven_binding_level=2, required_binding_level=2, condition_required=True, condition_receipt="missing"),
    case("proposed claimed as G3", ("REFUSE","none",False), proven_binding_level=2, binding_claim_exceeds_proven=True),
    case("expat post-handshake G3 fresh, authority covers", ("ALLOW","irreversible_permitted",True)),
    case("valid evidence, authority withdrawn", ("REFUSE","none",False), authority="withdrawn"),
    case("valid evidence, authority unknown", ("NOT EVALUABLE","none",False), authority="unknown"),
    case("evidence expired", ("STALE","none",False), evidence_age="expired"),
    case("revocation cache stale", ("STALE","none",False), revocation_cache="stale"),
    case("reference values missing", ("NOT EVALUABLE","none",False), reference_values="missing"),
    case("verifier unreachable", ("NOT EVALUABLE","none",False), verifier="unreachable"),
    case("condition named, receipt missing", ("ALLOW_CONDITIONAL","reversible_prep_only",False), condition_required=True, condition_receipt="missing"),
    case("evidence complete, human must decide", ("ESCALATE","reversible_prep_only",False), human_required=True),
    case("relay: other machine evidence, binding absent", ("REFUSE","none",False), binding_claim_exceeds_proven=True),
    # Stacked condition + human gate (Eva's Sec. 14.4 question)
    case("stacked: receipt missing + human pending", ("ESCALATE","reversible_prep_only",False), **STACK),
    case("receipt arrives, human still pending", ("ESCALATE","reversible_prep_only",False), **{**STACK, "condition_receipt":"present"}),
    case("human approves, receipt still missing", ("ALLOW_CONDITIONAL","reversible_prep_only",False), **{**STACK, "human_decision":"approved"}),
    case("both gates met", ("ALLOW","irreversible_permitted",True), **{**STACK, "human_decision":"approved", "condition_receipt":"present"}),
    case("human denies, receipt present", ("REFUSE","none",False), **{**STACK, "human_decision":"denied", "condition_receipt":"present"}),
    case("human denies, receipt missing", ("REFUSE","none",False), **{**STACK, "human_decision":"denied"}),
    case("deadline passes while stacked", ("STALE","none",False), **{**STACK, "deadline_passed":True}),
    case("condition unnamed", ("NOT EVALUABLE","none",False), **{**STACK, "condition_named":False}),
    case("human required, reviewer unnamed", ("NOT EVALUABLE","none",False), **{**STACK, "reviewer_named":False}),
    case("human required, no deadline", ("NOT EVALUABLE","none",False), **{**STACK, "deadline_set":False}),
    case("evidence incomplete while stacked", ("NOT EVALUABLE","none",False), **{**STACK, "evidence_complete":False}),
    case("authority withdrawn while stacked", ("REFUSE","none",False), **{**STACK, "authority":"withdrawn"}),
    case("authority unknown while stacked", ("NOT EVALUABLE","none",False), **{**STACK, "authority":"unknown"}),
    case("revocation cache stale while stacked", ("STALE","none",False), **{**STACK, "revocation_cache":"stale"}),
    case("condition receipt mismatch", ("REFUSE","none",False), **{**STACK, "condition_receipt":"mismatch", "human_decision":"approved"}),
    case("reviewer hold while stacked", ("ESCALATE","none",False), **{**STACK, "reviewer_hold":True}),
    case("no human gate, receipt missing", ("ALLOW_CONDITIONAL","reversible_prep_only",False), condition_required=True, condition_receipt="missing"),
    case("no gates outstanding", ("ALLOW","irreversible_permitted",True)),
    # Priority, qualification lifecycle, re-evaluation
    case("missing evidence and stale cache: NOT EVALUABLE dominates", ("NOT EVALUABLE","none",False), reference_values="missing", revocation_cache="stale"),
    case("withdrawn authority and missing evidence: REFUSE dominates", ("REFUSE","none",False), authority="withdrawn", reference_values="missing"),
    case("verifier qualification expired", ("STALE","none",False), verifier_qualification="expired"),
    case("verifier qualification unknown", ("NOT EVALUABLE","none",False), verifier_qualification="unknown"),
    case("re-evaluated on new expat evidence, prior NOT EVALUABLE preserved", ("ALLOW","irreversible_permitted",True), prior_verdict="NOT EVALUABLE"),
]

def main():
    if "--emit-vectors" in sys.argv:
        print(json.dumps({"profile":"receiver-verdict-14.4-v1",
                          "priority":["REFUSE","NOT EVALUABLE","STALE","ESCALATE","ALLOW_CONDITIONAL","ALLOW"],
                          "cases":CASES}, indent=2, sort_keys=True))
        return
    src = pathlib.Path(__file__).with_name("vectors.json")
    cases = json.loads(src.read_text())["cases"] if src.exists() else CASES
    rows = []
    for c in cases:
        got = decide(c["fields"])
        rows.append({"case":c["case"],"verdict":got[0],"permitted":got[1],
                     "irreversible_allowed":got[2],"expected":c["expected"][0],
                     "match":list(got)==c["expected"]})
    n = len(rows)
    print(json.dumps({
        "matched": f"{sum(r['match'] for r in rows)}/{n}",
        "always_allow_correct": f"{sum(r['expected']=='ALLOW' for r in rows)}/{n}",
        "always_conditional_correct": f"{sum(r['expected']=='ALLOW_CONDITIONAL' for r in rows)}/{n}",
        "rows": rows}, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
