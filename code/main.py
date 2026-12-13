"""Run the campaign agent over a requests CSV and write output.csv.

    py code/main.py                                   # all 500 scored requests -> ./output.csv
    py code/main.py --input dataset/sample_marketing_requests.csv --output code/runs/sample_output.csv

Each case's plan and trace are saved to code/traces/<run>/<case_id>.json, so an interrupted
run resumes where it stopped. A case that fails validation is reported and left out; rerun
to retry it. Nothing is written to the CSV that the agent did not produce."""
import argparse
import csv
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import agent

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
EXAMPLE_CASES = ["case_01", "case_12", "case_03"]  # one per objective, from the published samples


def load_examples(exclude):
    reqs = {r["case_id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "dataset", "sample_marketing_requests.csv"), encoding="utf-8"))}
    outs = {r["case_id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "dataset", "sample_output.csv"), encoding="utf-8"))}
    parts = []
    for cid in EXAMPLE_CASES:
        if cid == exclude:
            continue
        o = outs[cid]
        plan = {k: (json.loads(o[k]) if k.endswith("_json") else o[k]) for k in HEADER if k not in ("case_id", "unallocated_budget_usd")}
        parts.append(f"### Request\n{json.dumps(reqs[cid], ensure_ascii=False)}\n### Plan\n{json.dumps(plan, ensure_ascii=False, separators=(',', ':'))}")
    return "\n\n".join(parts)


def run_case(req, trace_dir):
    path = os.path.join(trace_dir, req["case_id"] + ".json")
    if os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))["plan"]
    t0 = time.time()
    plan, trace, _ = agent.plan(req, load_examples(exclude=req["case_id"]))
    json.dump({"case_id": req["case_id"], "seconds": round(time.time() - t0, 1), "trace": trace, "plan": plan},
              open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return plan


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=os.path.join(ROOT, "dataset", "marketing_requests.csv"))
    ap.add_argument("--output", default=os.path.join(ROOT, "output.csv"))
    ap.add_argument("--run", default=None, help="trace folder name (default: input file stem)")
    ap.add_argument("--cases", default="", help="comma-separated case_ids to run")
    ap.add_argument("--workers", type=int, default=int(os.environ.get("WORKERS", "4")))
    a = ap.parse_args()
    reqs = list(csv.DictReader(open(a.input, encoding="utf-8")))
    if a.cases:
        want = set(a.cases.split(","))
        reqs = [r for r in reqs if r["case_id"] in want]
    run = a.run or os.path.splitext(os.path.basename(a.input))[0]
    trace_dir = os.path.join(HERE, "traces", run)
    os.makedirs(trace_dir, exist_ok=True)

    plans, failures = {}, {}
    with ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(run_case, r, trace_dir): r["case_id"] for r in reqs}
        for i, f in enumerate(as_completed(futs), 1):
            cid = futs[f]
            try:
                plans[cid] = f.result()
                print(f"[{i}/{len(reqs)}] {cid} ok", flush=True)
            except Exception as e:  # visible, never silently filled
                failures[cid] = str(e)[:500]
                print(f"[{i}/{len(reqs)}] {cid} FAILED: {e}", file=sys.stderr, flush=True)

    with open(a.output, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(HEADER)
        for r in reqs:
            p = plans.get(r["case_id"])
            if p is None:
                continue
            w.writerow([r["case_id"]] + [json.dumps(p[k], ensure_ascii=False, separators=(",", ":")) if k.endswith("_json") else p[k] for k in HEADER[1:]])

    usage_path = os.path.join(trace_dir, "_usage.json")
    prev = json.load(open(usage_path)) if os.path.exists(usage_path) else {}
    for m, u in agent.USAGE.items():
        p = prev.setdefault(m, {"calls": 0, "input_tokens": 0, "output_tokens": 0})
        for k in p:
            p[k] += u[k]
    json.dump(prev, open(usage_path, "w"), indent=1)
    json.dump(failures, open(os.path.join(trace_dir, "_failures.json"), "w"), indent=1)
    print(f"wrote {len(plans)}/{len(reqs)} rows to {a.output}; failures={len(failures)}; usage this run={agent.USAGE}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
