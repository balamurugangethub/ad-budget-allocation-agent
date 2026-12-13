"""Evidence tools the campaign agent calls. Each tool reads the kickoff dataset and
respects the request's `as_of` cutoff: nothing reported after it is returned as a value."""
import glob
import os
import re
import sqlite3

DATA = os.environ.get("DATASET_DIR", os.path.join(os.path.dirname(__file__), "..", "dataset"))


def _q(db, sql, args=()):
    con = sqlite3.connect(os.path.join(DATA, db + ".sqlite"))
    con.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in con.execute(sql, list(args))]
    finally:
        con.close()


def _in(n):
    return ",".join("?" * n)


_BRIEFS = None


def get_brief(campaign_id):
    """Tool: the shared campaign brief (goal, audience, qualifying outcome, budget, deadline)."""
    global _BRIEFS
    if _BRIEFS is None:
        _BRIEFS = {}
        for p in glob.glob(os.path.join(DATA, "campaign_briefs", "*.md")):
            txt = open(p, encoding="utf-8").read()
            m = re.search(r"campaign_\d+", txt)
            if m:
                _BRIEFS[m.group(0)] = txt
    return _BRIEFS.get(campaign_id, "")


def get_scopes(case_id):
    """Tool: client scopes for the case, with eligibility and per-scope spend caps."""
    return _q("case_scopes", "select * from case_scopes where case_id=?", (case_id,))


def _latest(rows, key, as_of):
    """Latest snapshot per key visible at the cutoff; later snapshots are reported as hidden."""
    best, hidden = {}, []
    for r in sorted(rows, key=lambda r: r["reported_on"]):
        if r["reported_on"] > as_of:
            hidden.append({"report_id": r.get("report_id"), "reported_on": r["reported_on"]})
            continue
        best[tuple(r[k] for k in key)] = r
    return list(best.values()), hidden


def _rate(num, den):
    return None if num is None or not den else round(100.0 * num / den, 2)


def get_performance(scope_ids, ad_ids, as_of, success_event, secondary_metric, secondary_limit, operator):
    """Tool: deliveries for scopes/ads up to the cutoff, joined to their outcome and secondary
    reports, with cost per outcome and secondary rate computed from the underlying counts."""
    if not scope_ids and not ad_ids:
        return []
    cond, args = [], []
    if scope_ids:
        cond.append(f"scope_id in ({_in(len(scope_ids))})"); args += scope_ids
    if ad_ids:
        cond.append(f"ad_id in ({_in(len(ad_ids))})"); args += ad_ids
    dels = _q("delivery_report", f"select * from delivery_report where ({' or '.join(cond)}) and delivery_date<=?", args + [as_of])
    if not dels:
        return []
    dids = [d["delivery_id"] for d in dels]
    outs, out_hidden = _latest(_q("outcome_reports", f"select * from outcome_reports where delivery_id in ({_in(len(dids))})", dids), ("delivery_id", "event"), as_of)
    secs, sec_hidden = _latest(_q("secondary_reports", f"select * from secondary_reports where delivery_id in ({_in(len(dids))})", dids), ("delivery_id", "metric"), as_of)
    res = []
    for d in dels:
        o = [x for x in outs if x["delivery_id"] == d["delivery_id"]]
        s = [x for x in secs if x["delivery_id"] == d["delivery_id"]]
        main = [x for x in o if x["event"] == success_event]
        sec = [x for x in s if x["metric"] == secondary_metric]
        row = dict(d, outcome_reports=o, secondary_reports=s)
        if main:
            m = main[0]
            row["primary_calc"] = {
                "report_id": m["report_id"], "count": m["count"],
                "status": "pending" if m["count"] is None else "confirmed",
                "settles_on": m["settles_on"],
                "cost_per_outcome": round(d["spend_usd"] / m["count"], 2) if m["count"] else None,
            }
        if sec:
            x = sec[0]
            v = _rate(x["numerator"], x["denominator"])
            ok = None if v is None or secondary_limit is None else (v <= secondary_limit if operator == "<=" else v >= secondary_limit)
            row["secondary_calc"] = {"report_id": x["report_id"], "value_pct": v, "numerator": x["numerator"],
                                     "denominator": x["denominator"], "settles_on": x["settles_on"],
                                     "status": "pending" if x["numerator"] is None else "confirmed", "meets_limit": ok}
        res.append(row)
    hidden_ids = {h["report_id"] for h in out_hidden + sec_hidden}
    if hidden_ids:
        res.append({"note": "reports published after as_of are excluded", "excluded_report_ids": sorted(hidden_ids)})
    return res


def get_ad_limits(scope_ids, as_of):
    """Tool: ad-specific spend or fulfillment caps in force at the cutoff."""
    if not scope_ids:
        return []
    rows = _q("ad_limits", f"select * from ad_limits where scope_id in ({_in(len(scope_ids))})", scope_ids)
    return [dict(r, in_force=r["effective_on"] <= as_of and r["reported_on"] <= as_of) for r in rows]


def get_ab_tests(delivery_ids, as_of):
    """Tool: completed comparisons touching these deliveries; arms reported after the cutoff are flagged."""
    if not delivery_ids:
        return []
    cids = {r["comparison_id"] for r in _q("ab_tests", f"select comparison_id from ab_tests where delivery_id in ({_in(len(delivery_ids))})", delivery_ids)}
    if not cids:
        return []
    rows = _q("ab_tests", f"select * from ab_tests where comparison_id in ({_in(len(cids))})", sorted(cids))
    return [dict(r, available_at_cutoff=r["reported_on"] <= as_of) for r in rows]


def get_video_segments(delivery_ids, as_of):
    """Tool: segment engagement (timestamps from the start of the original video)."""
    if not delivery_ids:
        return []
    rows = _q("video_segment_metrics", f"select * from video_segment_metrics where delivery_id in ({_in(len(delivery_ids))}) and reported_on<=?", delivery_ids + [as_of])
    for r in rows:
        r["window"] = f"{r['segment_start_ms']/1000:.1f}s-{r['segment_end_ms']/1000:.1f}s"
    return rows


def get_ads(campaign_id, ad_ids=()):
    """Tool: campaign and peer creatives (copy, CTA, media path) for the campaign."""
    rows = _q("ads", "select * from ads where campaign_id=?", (campaign_id,))
    if ad_ids:
        extra = [a for a in ad_ids if a not in {r["ad_id"] for r in rows}]
        if extra:
            rows += _q("ads", f"select * from ads where ad_id in ({_in(len(extra))})", extra)
    return rows


def peer_scopes(scope_ids):
    """Peer delivery scopes carry no case_id; return their descriptions."""
    if not scope_ids:
        return []
    return _q("case_scopes", f"select * from case_scopes where scope_id in ({_in(len(scope_ids))})", scope_ids)


def funding_candidates(req, scopes, perf, limits):
    """Tool: one row per (ad, client scope) pooling that pair's deliveries. Computes the
    primary metric for the request objective, the pooled secondary rate, and the spend room
    (scope cap and any ad limit in force). Pending or missing counts stay null, never 0."""
    lim = float(req["secondary_limit_pct"]) if req.get("secondary_limit_pct") else None
    op = req.get("secondary_operator") or "<="
    val = float(req["outcome_value_usd"]) if req.get("outcome_value_usd") else None
    inc = float(req["incentive_cost_usd"]) if req.get("incentive_cost_usd") else 0.0
    scope_by = {s["scope_id"]: s for s in scopes}
    groups = {}
    for p in perf:
        if p.get("scope_id") in scope_by:
            groups.setdefault((p["ad_id"], p["scope_id"]), []).append(p)
    out = []
    for (ad, sid), ps in sorted(groups.items()):
        s = scope_by[sid]
        spend = round(sum(p["spend_usd"] for p in ps), 2)
        prim = [p.get("primary_calc") for p in ps]
        sec = [p.get("secondary_calc") for p in ps]
        known = all(x and x["count"] is not None for x in prim)
        outcomes = sum(x["count"] for x in prim) if known else None
        sknown = all(x and x["numerator"] is not None for x in sec)
        num = sum(x["numerator"] for x in sec) if sknown else None
        den = sum(x["denominator"] or 0 for x in sec) if sknown else None
        rate = _rate(num, den)
        ok = None if rate is None or lim is None else (rate <= lim if op == "<=" else rate >= lim)
        ad_lims = [l for l in limits if l["ad_id"] == ad and l["scope_id"] == sid and l["in_force"]]
        caps = [s["max_spend_usd"]] + [l["max_spend_usd"] for l in ad_lims]
        room = min([c for c in caps if c is not None], default=None) if s["eligible"] else 0
        row = {
            "ad_id": ad, "scope_id": sid, "eligible": bool(s["eligible"]), "spend_usd": spend,
            "delivery_ids": [p["delivery_id"] for p in ps], "qualifying_outcomes": outcomes,
            "primary_status": "confirmed" if known else "pending_or_missing",
            "cost_per_outcome": round(spend / outcomes, 2) if outcomes else None,
            "secondary_rate_pct": rate, "secondary_counts": [num, den],
            "secondary_status": "confirmed" if sknown and sec else ("pending" if any(x and x["status"] == "pending" for x in sec) else "unavailable"),
            "meets_secondary_limit": ok, "spend_room_usd": room,
            "unit_capacity_limits": [l["remaining_capacity"] for l in ad_lims if l["remaining_capacity"] is not None],
        }
        if val is not None and outcomes is not None:
            row["net_value_usd"] = round(outcomes * (val - inc) - spend, 2)
            row["net_value_per_dollar"] = round(row["net_value_usd"] / spend, 2) if spend else None
        out.append(row)
    return out


def _score(objective, c):
    """Sort key (lower = better) for the request objective."""
    if objective == "net_value":
        return -(c.get("net_value_per_dollar") if c.get("net_value_per_dollar") is not None else -1e9)
    if objective == "max_confirmed_outcomes":
        return -((c["qualifying_outcomes"] or 0) / c["spend_usd"] if c["spend_usd"] else 0)
    return c["cost_per_outcome"] if c["cost_per_outcome"] is not None else 1e9


def scope_rankings(req, scopes, cands):
    """Tool: per eligible client scope, rank candidates on the objective. `fundable` = confirmed
    primary result and a confirmed pass on the secondary limit; others are listed with the reason."""
    out = []
    for s in scopes:
        cs = [c for c in cands if c["scope_id"] == s["scope_id"]]
        if not cs:
            continue
        fundable = sorted((c for c in cs if c["primary_status"] == "confirmed" and c["meets_secondary_limit"] is True), key=lambda c: _score(req["objective"], c))
        blocked = []
        for c in cs:
            if c in fundable:
                continue
            why = ("secondary fails limit" if c["meets_secondary_limit"] is False else
                   "secondary pending/unavailable at cutoff" if c["meets_secondary_limit"] is None else "primary pending/missing")
            blocked.append({"ad_id": c["ad_id"], "reason": why})
        out.append({"scope_id": s["scope_id"], "eligible": bool(s["eligible"]), "scope_cap_usd": s["max_spend_usd"],
                    "ranked_fundable": [{"ad_id": c["ad_id"], "cost_per_outcome": c["cost_per_outcome"],
                                         "net_value_per_dollar": c.get("net_value_per_dollar"), "qualifying_outcomes": c["qualifying_outcomes"],
                                         "spend_usd": c["spend_usd"], "spend_room_usd": c["spend_room_usd"]} for c in fundable],
                    "not_fundable": blocked})
    return out


def baseline_plan(req, scopes, cands):
    """Tool: greedy reference allocation. Walk every fundable (ad, eligible scope) pair best-first on the
    objective and give each as much as its spend room, the scope's remaining cap, and the remaining budget allow.
    Ignores question-specific instructions and unit capacities; the planner adjusts for those and explains why."""
    left = float(req["budget_usd"])
    cap_left = {s["scope_id"]: (s["max_spend_usd"] if s["max_spend_usd"] is not None else float("inf")) for s in scopes if s["eligible"]}
    pairs = sorted((c for c in cands if c["scope_id"] in cap_left and c["primary_status"] == "confirmed" and c["meets_secondary_limit"] is True),
                   key=lambda c: _score(req["objective"], c))
    plan = []
    if "at most one complete block" in req["question"].lower():
        # One indivisible block at its signed amount (spend room); projected = floor(amount / spend x outcomes).
        def proj(c):
            return int(c["spend_room_usd"] / c["spend_usd"] * c["qualifying_outcomes"]) if c["spend_usd"] else 0
        def gain(c):
            if req["objective"] == "net_value" and c.get("net_value_per_dollar") is not None:
                return c["net_value_per_dollar"] * c["spend_room_usd"]
            return proj(c)
        fits = [c for c in pairs if c["spend_room_usd"] and c["spend_room_usd"] <= min(left, cap_left[c["scope_id"]])]
        if fits:
            c = max(fits, key=lambda c: (gain(c), -c["spend_room_usd"]))
            plan.append({"ad_variant_id": c["ad_id"], "scope_id": c["scope_id"], "allocation_usd": c["spend_room_usd"],
                         "why": f"one complete block; projected {proj(c)} outcomes, best of the blocks that fit the budget"})
            left -= c["spend_room_usd"]
        return {"allocations": plan, "unallocated_usd": round(left, 2),
                "note": "Reference only: the question allows one complete block, so this picks the block with the best projection."}
    for c in pairs:
        amt = min(c["spend_room_usd"] or 0, cap_left[c["scope_id"]], left)
        if amt <= 0:
            continue
        plan.append({"ad_variant_id": c["ad_id"], "scope_id": c["scope_id"], "allocation_usd": round(amt, 2),
                     "why": f"rank by {req['objective']}; limited by " + ("budget" if amt == left else "scope cap" if amt == cap_left[c['scope_id']] else "spend room/ad limit")})
        cap_left[c["scope_id"]] -= amt
        left -= amt
    return {"allocations": plan, "unallocated_usd": round(left, 2),
            "note": "Reference only: follow it unless the question's instructions, counting rule, or a unit capacity changes the answer."}


def build_evidence(req, describe_media=None):
    """Run the retrieval tools for one request and return (evidence, trace)."""
    trace = []
    as_of, camp = req["as_of"], req["campaign_id"]
    lim = float(req["secondary_limit_pct"]) if req.get("secondary_limit_pct") else None
    op = req.get("secondary_operator") or "<="

    def call(name, fn, *a):
        out = fn(*a)
        trace.append({"tool": name, "args": [x if isinstance(x, (str, int, float, type(None))) else repr(x)[:160] for x in a],
                      "result_size": len(out) if hasattr(out, "__len__") else 1})
        return out

    brief = call("get_brief", get_brief, camp)
    scopes = call("get_scopes", get_scopes, req["case_id"])
    sids = [s["scope_id"] for s in scopes]
    ads = call("get_ads", get_ads, camp)
    peer_ids = [a["ad_id"] for a in ads if a["ad_source"] == "peer"]
    perf = call("get_performance", get_performance, sids, [], as_of, req["success_event"], req["secondary_metric"], lim, op)
    peer_perf = call("get_performance(peer)", get_performance, [], peer_ids, as_of, req["success_event"], req["secondary_metric"], lim, op) if peer_ids else []
    peer_perf = [p for p in peer_perf if p.get("scope_id") not in sids]
    dids = [p["delivery_id"] for p in perf + peer_perf if "delivery_id" in p]
    limits = call("get_ad_limits", get_ad_limits, sids, as_of)
    tests = call("get_ab_tests", get_ab_tests, dids, as_of)
    segs = call("get_video_segments", get_video_segments, dids, as_of)
    used_ads = {p["ad_id"] for p in perf + peer_perf if "ad_id" in p}
    ad_rows = [a for a in ads if a["ad_id"] in used_ads or a["ad_source"] == "campaign"]
    if describe_media:
        for a in ad_rows:
            if a["media_path"] and a["ad_id"] in used_ads:
                a["media_description"] = describe_media(a["media_path"])
                trace.append({"tool": "inspect_creative", "args": [a["ad_id"], a["media_path"]]})
    cands = call("funding_candidates", funding_candidates, req, scopes, perf, limits)
    ev = {
        "request": req, "brief": brief, "client_scopes": scopes,
        "scope_rankings": call("scope_rankings", scope_rankings, req, scopes, cands),
        "baseline_plan": call("baseline_plan", baseline_plan, req, scopes, cands), "funding_candidates": cands,
        "peer_scopes": peer_scopes(sorted({p["scope_id"] for p in peer_perf if "scope_id" in p})),
        "ads": ad_rows, "client_performance": perf, "peer_performance": peer_perf,
        "ad_limits": limits, "ab_tests": tests, "video_segments": segs,
    }
    return ev, trace
