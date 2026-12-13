"""Evaluator for the campaign agent.

    py code/evaluation/main.py --pred output.csv --requests dataset/marketing_requests.csv [--judge]
    py code/evaluation/main.py --pred code/runs_sample.csv --requests dataset/sample_marketing_requests.csv --gold dataset/sample_output.csv

For every case it re-runs the retrieval tools independently and checks three stages:
  Evidence  - cited IDs exist, belong to this case's scopes/campaign, and were reported by as_of.
  Reasoning - decision metrics recomputed from the underlying counts; analyzed tests use both arms;
              proposed tests have arms/varied/held_fixed/decision_rule, and cost/timing when the question gives prices or dates.
  Decision  - allocations only in eligible client scopes, within spend room and budget, never on a
              failing or unsettled secondary, and the best passing candidate per funded scope.
--judge adds a Gemini review of whether the rationale and creative claims follow from the evidence.
--gold scores allocations against worked plans. Writes evaluation/evaluation.md (one verdict per case)."""
import argparse
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
sys.path.insert(0, CODE)
import agent  # noqa: E402
import tools  # noqa: E402

HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
REPORT_DATES = {}


def _report_dates():
    if not REPORT_DATES:
        for db, tbl, key in [("outcome_reports", "outcome_reports", "report_id"), ("secondary_reports", "secondary_reports", "report_id"),
                             ("ad_limits", "ad_limits", "limit_id"), ("video_segment_metrics", "video_segment_metrics", "segment_report_id"),
                             ("ab_tests", "ab_tests", "comparison_id")]:
            for r in tools._q(db, f"select {key} as k, reported_on from {tbl}"):
                REPORT_DATES[r["k"]] = max(REPORT_DATES.get(r["k"], ""), r["reported_on"])
    return REPORT_DATES


def better(objective, a, b):
    """True if candidate a beats b on the request objective (higher net value per $, more outcomes per $, lower CPO)."""
    if objective == "net_value":
        return (a.get("net_value_per_dollar") or -1e9) > (b.get("net_value_per_dollar") or -1e9) + 1e-9
    if objective == "max_confirmed_outcomes":
        ea = (a["qualifying_outcomes"] or 0) / a["spend_usd"] if a["spend_usd"] else 0
        eb = (b["qualifying_outcomes"] or 0) / b["spend_usd"] if b["spend_usd"] else 0
        return ea > eb + 1e-9
    return (a["cost_per_outcome"] or 1e9) < (b["cost_per_outcome"] or 1e9) - 1e-9


TRACE_DIR = None  # set from --traces: the agent's own justifications live in the trace, not in output.csv


def check_case(row, req):
    issues = {"evidence": [], "reasoning": [], "decision": []}
    try:
        plan = {k: json.loads(row[k]) for k in HEADER if k.endswith("_json")}
        plan["rationale"] = row["rationale"]
    except (json.JSONDecodeError, KeyError) as e:
        return "FAIL", {"decision": [f"unparseable row: {e}"]}, None
    tp = os.path.join(TRACE_DIR, req["case_id"] + ".json") if TRACE_DIR else None
    if tp and os.path.exists(tp):
        saved = json.load(open(tp, encoding="utf-8"))["plan"]
        for k in ("baseline_deviation", "skipped_scopes", "partial_funding"):
            if k in saved:
                plan[k] = saved[k]
    ev, _ = tools.build_evidence(req)
    # Re-use the agent's strict validator (types, IDs, eligibility, caps, budget, failing secondary).
    for e in agent.validate(plan, req, ev):
        (issues["evidence"] if "source_id" in e or "comparison_id" in e else issues["decision"]).append(e)
    budget = float(req["budget_usd"])
    spent = sum(a["allocation_usd"] for a in plan["allocations_json"])
    try:
        if abs(float(row["unallocated_budget_usd"]) - (budget - spent)) > 0.01:
            issues["decision"].append(f"unallocated {row['unallocated_budget_usd']} != budget {budget} - allocated {spent}")
    except ValueError:
        issues["decision"].append("unallocated_budget_usd is not a number")
    # Evidence: nothing cited that was reported after the cutoff.
    dates = _report_dates()
    for r in plan["evidence_refs_json"]:
        d = dates.get(r.get("source_id"))
        if d and d > req["as_of"]:
            issues["evidence"].append(f"{r['source_id']} was reported {d}, after as_of {req['as_of']}")
    if not any(str(r.get("source_id", "")).startswith(("outcome-report", "secondary-report")) for r in plan["evidence_refs_json"]) and ev["funding_candidates"]:
        issues["evidence"].append("no outcome or secondary report cited")
    # Reasoning: recompute decision metrics from counts.
    cands = {(c["ad_id"], c["scope_id"]): c for c in ev["funding_candidates"]}
    for m in plan["decision_metrics_json"]:
        c = cands.get((m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")))
        if not c:
            continue
        sec = m.get("secondary") or {}
        if c["secondary_rate_pct"] is not None and isinstance(sec.get("value"), (int, float)) and abs(sec["value"] - c["secondary_rate_pct"]) > 0.6:
            issues["reasoning"].append(f"{c['ad_id']}/{c['scope_id']}: secondary {sec['value']} vs recomputed {c['secondary_rate_pct']}")
        if c["secondary_status"] != "confirmed" and sec.get("meets_limit") is not None:
            issues["reasoning"].append(f"{c['ad_id']}/{c['scope_id']}: secondary is {c['secondary_status']} but meets_limit={sec.get('meets_limit')}")
        prim = m.get("primary") or {}
        if req["objective"] == "cost_per_outcome" and c["cost_per_outcome"] and isinstance(prim.get("value"), (int, float)) \
                and abs(prim["value"] - c["cost_per_outcome"]) > 0.05 * c["cost_per_outcome"] + 0.01:
            issues["reasoning"].append(f"{c['ad_id']}/{c['scope_id']}: CPO {prim['value']} vs pooled {c['cost_per_outcome']} (may be a per-delivery figure)")
    q = req["question"].lower()
    for c in plan["comparisons_json"]:
        if c.get("status") == "analyzed" and len(c.get("arms") or []) < 2:
            issues["reasoning"].append(f"analyzed {c.get('comparison_id')} reports fewer than two arms")
        if c.get("status") == "proposed":
            if not c.get("decision_rule"):
                issues["reasoning"].append("proposed test has no decision_rule")
            if re.search(r"\$\d+.*(per arm|fee|setup|cost)", q) and not any(k in c for k in ("estimated_cost_usd", "test_cost_usd", "cost_usd")):
                issues["reasoning"].append("question gives test prices but the proposal has no cost estimate")
    if ("test" in q and ("propose" in q or "what to test" in q)) and not any(c.get("status") == "proposed" for c in plan["comparisons_json"]):
        issues["reasoning"].append("question asks for a test but none is proposed")
    if ev["ab_tests"] and any(t["available_at_cutoff"] for t in ev["ab_tests"]) and not any(c.get("status") == "analyzed" for c in plan["comparisons_json"]):
        issues["reasoning"].append("a completed comparison was available but not analyzed")
    # Decision: each funded scope uses the best passing candidate.
    funded = {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in plan["allocations_json"]}
    for ad, sid in funded:
        mine = cands.get((ad, sid))
        if not mine:
            issues["decision"].append(f"{ad}/{sid} has no delivery evidence in this scope")
            continue
        rivals = [c for (a2, s2), c in cands.items() if s2 == sid and a2 != ad and c["meets_secondary_limit"] is True and c["primary_status"] == "confirmed"]
        for r in ([] if "at most one complete block" in req["question"].lower() else rivals):  # block questions: chosen by projected total, not rate
            if better(req["objective"], r, mine):
                issues["decision"].append(f"{sid}: {r['ad_id']} beats funded {ad} on {req['objective']} and also passes the limit (check the question's override)")
    n_dec = len(issues["decision"])
    n_all = sum(len(v) for v in issues.values())
    verdict = "FAIL" if any("exceeds" in e or "not eligible" in e or "fails the limit" in e or "budget" in e for e in issues["decision"]) \
        else "WARN" if n_all else "PASS"
    return verdict, issues, plan


def gold_score(plan, gold_row):
    g = json.loads(gold_row["allocations_json"])
    gs = {(a["ad_variant_id"], a["scope"]["scope_id"]): float(a["allocation_usd"]) for a in g}
    ms = {(a["ad_variant_id"], a["scope"]["scope_id"]): float(a["allocation_usd"]) for a in plan["allocations_json"]}
    exact = gs.keys() == ms.keys() and all(abs(gs[k] - ms[k]) < 0.01 for k in gs)
    pairs = len(gs.keys() & ms.keys()) / len(gs.keys() | ms.keys()) if (gs or ms) else 1.0  # both empty = agreement
    overlap = sum(min(gs[k], ms.get(k, 0)) for k in gs)
    dollars = overlap / max(sum(gs.values()), sum(ms.values()), 1e-9) if (gs or ms) else 1.0
    return {"exact": exact, "pair_jaccard": round(pairs, 2), "dollar_overlap": round(dollars, 2)}


JUDGE = """You are reviewing an AI marketing agent's budget plan. Given the evidence and the plan, answer in JSON:
{"supported": true|false, "problems": ["..."]}. Flag only concrete problems: a claim about a creative or a test
that the evidence does not support, credit given to a creative element the comparison did not isolate, a pending
result treated as final, a question requirement left unanswered, or a rationale that contradicts the allocations.
Keep each problem under 25 words. Use at most 4 problems."""


def judge(plan, req):
    ev, _ = tools.build_evidence(req, describe_media=agent.describe_media)
    txt = agent.llm(JUDGE, "EVIDENCE:\n" + json.dumps(agent._compact(ev), ensure_ascii=False, separators=(",", ":"))[:120000] +
                    "\n\nPLAN:\n" + json.dumps(plan, ensure_ascii=False), temperature=0)
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        return {"supported": None, "problems": ["judge returned invalid JSON"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pred", required=True)
    ap.add_argument("--requests", required=True)
    ap.add_argument("--gold")
    ap.add_argument("--judge", action="store_true")
    ap.add_argument("--out", default=os.path.join(HERE, "evaluation.md"))
    ap.add_argument("--traces", help="trace folder written by main.py (default: code/traces/<requests file stem>)")
    a = ap.parse_args()
    global TRACE_DIR
    TRACE_DIR = a.traces or os.path.join(CODE, "traces", os.path.splitext(os.path.basename(a.requests))[0])
    reqs ={r["case_id"]: r for r in csv.DictReader(open(a.requests, encoding="utf-8"))}
    rows = list(csv.DictReader(open(a.pred, encoding="utf-8", newline="")))
    gold = {r["case_id"]: r for r in csv.DictReader(open(a.gold, encoding="utf-8"))} if a.gold else {}
    header_ok = list(rows[0].keys()) == HEADER if rows else False
    got = [r["case_id"] for r in rows]
    missing = sorted(set(reqs) - set(got), key=lambda x: int(x.split("_")[1]))
    dupes = sorted({c for c in got if got.count(c) > 1})
    lines, counts, gs = [], {"PASS": 0, "WARN": 0, "FAIL": 0}, []
    for r in rows:
        req = reqs.get(r["case_id"])
        if not req:
            lines.append(f"### {r['case_id']} — FAIL\n- not a scored case_id\n"); counts["FAIL"] += 1; continue
        verdict, issues, plan = check_case(r, req)
        extra = []
        if plan and a.judge:
            j = judge(plan, req)
            if j.get("supported") is False:
                issues.setdefault("reasoning", []).extend("judge: " + p for p in j.get("problems", []))
                verdict = "WARN" if verdict == "PASS" else verdict
            extra.append(f"- LLM judge: supported={j.get('supported')}")
        if plan and r["case_id"] in gold:
            s = gold_score(plan, gold[r["case_id"]]); gs.append(s)
            extra.append(f"- vs worked plan: exact={s['exact']} pair_jaccard={s['pair_jaccard']} dollar_overlap={s['dollar_overlap']}")
        counts[verdict] += 1
        alloc = ", ".join(f"{x['ad_variant_id']}@{x['scope']['scope_id']}=${x['allocation_usd']}" for x in (plan or {}).get("allocations_json", [])) or "none"
        body = [f"### {r['case_id']} — {verdict}", f"- Allocation: {alloc}; unallocated ${r['unallocated_budget_usd']}"]
        if plan and plan.get("baseline_deviation"):
            body.append(f"- Departs from tool baseline because: {plan['baseline_deviation']}")
        for stage in ("evidence", "reasoning", "decision"):
            body.append(f"- {stage.capitalize()}: " + ("; ".join(issues.get(stage, [])) if issues.get(stage) else "ok"))
        lines.append("\n".join(body + extra) + "\n")
    summary = [f"# Evaluation report", "", f"- Predictions: `{os.path.basename(a.pred)}` ({len(rows)} rows) vs `{os.path.basename(a.requests)}` ({len(reqs)} requests)",
               f"- Header matches contract: {header_ok}; missing cases: {missing or 'none'}; duplicate cases: {dupes or 'none'}",
               f"- Verdicts: PASS {counts['PASS']}, WARN {counts['WARN']}, FAIL {counts['FAIL']}"]
    if gs:
        summary.append(f"- Worked-plan agreement: exact allocations {sum(s['exact'] for s in gs)}/{len(gs)}, "
                       f"mean pair Jaccard {sum(s['pair_jaccard'] for s in gs)/len(gs):.2f}, mean dollar overlap {sum(s['dollar_overlap'] for s in gs)/len(gs):.2f}")
    summary += ["", "Checks per case: Evidence (IDs exist, in scope, reported by as_of), Reasoning (metrics recomputed from counts, "
                "tests use both arms / have decision rules and cost-timing when asked), Decision (eligibility, spend room, budget, "
                "secondary limit, best passing candidate per scope). FAIL = a hard constraint broken; WARN = a soft check to review.", ""]
    open(a.out, "w", encoding="utf-8", newline="\n").write("\n".join(summary + lines))
    print("\n".join(summary[:5]))


if __name__ == "__main__":
    main()
