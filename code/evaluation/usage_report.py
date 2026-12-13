"""Write evaluation/usage_report.md from the token counters saved by code/main.py.

    py code/evaluation/usage_report.py --run marketing_requests --requests 500
"""
import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
# Standard paid-tier list prices, USD per 1M tokens (input, output incl. thinking).
# gemini-3.5-flash-lite: https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite (checked 2026-12-12).
# Models without a verified price are reported as "not verified" rather than guessed.
PRICES = {"gemini-3.5-flash-lite": (0.30, 2.50)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="marketing_requests")
    ap.add_argument("--requests", type=int, required=True)
    a = ap.parse_args()
    usage = json.load(open(os.path.join(HERE, "..", "traces", a.run, "_usage.json")))
    rows, tin, tout, calls, cost, unpriced = [], 0, 0, 0, 0.0, []
    for m, u in sorted(usage.items()):
        p = PRICES.get(m)
        c = (u["input_tokens"] * p[0] + u["output_tokens"] * p[1]) / 1e6 if p else None
        if c is None:
            unpriced.append(m)
        else:
            cost += c
        tin += u["input_tokens"]; tout += u["output_tokens"]; calls += u["calls"]
        rows.append(f"| Google | {m} | {u['calls']} | {u['input_tokens']:,} | {u['output_tokens']:,} | {u['input_tokens'] + u['output_tokens']:,} | "
                    + (f"${c:.4f}" if c is not None else "price not verified") + " |")
    n = a.requests
    md = [
        "# Token usage and cost report", "",
        f"Run: the final full-dataset run that produced the submitted `output.csv` ({n} requests).", "",
        "Calls were made on the Gemini API free tier, so the **amount actually billed was $0**. The estimate below applies standard paid-tier list prices.", "",
        "| Provider | Model | Calls | Input tokens | Output tokens | Total tokens | Est. cost |",
        "|---|---|---:|---:|---:|---:|---:|", *rows,
        f"| **Total** | | **{calls}** | **{tin:,}** | **{tout:,}** | **{tin + tout:,}** | **${cost:.4f}**{'*' if unpriced else ''} |", "",
        f"- Average tokens per request: {(tin + tout) / n:,.0f} (input {tin / n:,.0f}, output {tout / n:,.0f})",
        f"- Average model calls per request: {calls / n:.2f}",
        f"- Estimated cost per request: ${cost / n:.5f}{'*' if unpriced else ''}", "",
        "Output tokens include thinking tokens. Creative inspections are cached per media file, so each image or video is analysed once and reused across requests. "
        "Planner calls above one per request are validation repairs; the third attempt escalates to a stronger model.",
    ]
    if unpriced:
        md.append(f"\n\\* Excludes {', '.join(unpriced)}: no verified list price found, so they are not priced rather than guessed. Their token counts are included in the totals.")
    open(os.path.join(HERE, "usage_report.md"), "w", encoding="utf-8", newline="\n").write("\n".join(md) + "\n")
    print("\n".join(md[6:6 + len(rows) + 3]))


if __name__ == "__main__":
    main()
