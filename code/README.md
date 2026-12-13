# Are the Campaigns Working? — campaign budget agent

An agent that reads a client's brief, retrieves delivery and outcome evidence up to the request's `as_of` cutoff,
inspects the creatives with a vision model, and returns a budget plan in the `output.csv` contract. Every plan is
checked by a strict validator before it is accepted; failures go back to the model with the exact errors.

## Glossary

- **Scope:** one eligible market, audience and channel combination for a client (`case_scopes`), with its own spend cap. Budget is allocated per ad × scope. A scope of another client is *foreign*.
- **Primary metric / objective:** what the client optimizes: `cost_per_outcome`, `max_confirmed_outcomes` or `net_value` (outcomes × (value − incentive) − spend), counting only the request's `success_event`.
- **Secondary metric and limit:** a guard-rail rate (for example late deliveries %) with a limit and operator from the request; an ad that breaks it cannot be funded even if cheaper.
- **Pending / unavailable:** *pending* means the report exists but its count is not final at `as_of`; *unavailable* means no report is visible at `as_of`. Neither counts as a pass.
- **Fundable:** the primary result is confirmed and the secondary result is a confirmed pass.
- **Peer ads:** other clients' creatives, retrieved only for comparison; never funded.

## Output (`output.csv`, one row per scored request)

| Column | Content |
|---|---|
| `case_id` | request id |
| `allocations_json` | JSON array: ad, scope and USD amount for each funded placement |
| `unallocated_budget_usd` | budget − allocations, computed in code |
| `decision_metrics_json` | JSON array: primary and secondary result per considered ad × scope, with counts and status |
| `creative_recommendations_json` | JSON array: changes to creatives, citing timestamps, copy or source ids |
| `comparisons_json` | JSON array: analyzed A/B tests and proposed tests (arms, varied, held fixed, decision rule, cost) |
| `evidence_refs_json` | JSON array: the source ids behind each claim |
| `rationale` | plain-text explanation |

## Setup

- Python 3.10+ (tested on 3.14). **No third-party packages**: HTTP calls use the standard library.
- A Gemini API key (the free tier is enough): set `GEMINI_API_KEY` in the environment, or put
  `GEMINI_API_KEY=...` in `code/.env` (that file is git-ignored and excluded from the zip).
- The kickoff `dataset/` folder next to `code/` (or set `DATASET_DIR`).

## Reproduce `output.csv`

```bash
python code/main.py            # all 500 scored requests -> ./output.csv
```

Useful options: `--input dataset/sample_marketing_requests.csv --output code/runs_sample.csv --run sample`,
`--cases case_36,case_37`, `--workers 3`. Each case's plan and full trace is saved to `code/traces/<run>/<case_id>.json`;
an interrupted run resumes and skips finished cases. A case that cannot pass validation is listed in
`code/traces/<run>/_failures.json`, left out of the CSV (never filled in by hand), and the command exits 1; a run with failures is not submitted: rerun until every case passes.
The submitted run has **500/500 rows and 0 failures**.

Evaluate:

```bash
python code/evaluation/main.py --pred output.csv --requests dataset/marketing_requests.csv   # -> code/evaluation/evaluation.md
python code/evaluation/main.py --pred code/runs_sample.csv --requests dataset/sample_marketing_requests.csv --gold dataset/sample_output.csv --out code/evaluation/sample_evaluation.md
python code/evaluation/usage_report.py --run marketing_requests --requests 500
```

## How it works (execution path)

1. **`main.py`** reads each request and calls `agent.plan(req, examples)`.
2. **`tools.build_evidence`** runs the retrieval tools (all cut off at `as_of`; anything reported later is excluded and its ids are listed in the evidence saved in the trace):
   `get_brief`, `get_scopes` (eligibility, scope caps), `get_ads` (client + peer creatives), `get_performance`
   (deliveries joined by `delivery_id` to the latest outcome and secondary snapshot visible at the cutoff; pending
   counts stay `null`, never 0), `get_ad_limits` (in force only if effective and reported by `as_of`), `get_ab_tests`
   (arms flagged if reported after the cutoff), `get_video_segments`, then three derived tools:
   - `funding_candidates`: one row per ad × client scope with pooled spend, outcomes, cost per outcome, net value
     (`outcomes × (value − incentive) − spend`), pooled secondary rate from numerator/denominator, and spend room
     (minimum of scope cap and ad limits).
   - `scope_rankings`: per scope, fundable ads (confirmed primary + confirmed pass on the limit) sorted on the objective; the rest with the reason.
   - `baseline_plan`: greedy reference allocation, best fundable pair first, each filled to its room, the scope's remaining cap and the budget.
3. **`agent.describe_media`** inspects each creative once with Gemini vision (video timeline with mm:ss timestamps,
   image text verbatim, carousel cards in order) and caches the result in `code/cache/media.json`.
4. **Planner, `agent.plan`** (`gemini-3.5-flash-lite`, prompt in `prompts/planner.md`, three worked sample plans as format examples, never the case's own)
   reads the question and the evidence and writes the six model-written fields (`case_id` and `unallocated_budget_usd` are filled in by code). It starts from the baseline plan and may change it
   only by naming the question instruction or evidence that requires it (`baseline_deviation`). It also computes and reports
   the metrics, analyzes completed A/B tests (both arms, what changed, what stayed fixed), proposes tests with a decision rule
   and cost/timing when the question gives prices or dates, and writes creative recommendations citing timestamps or copy.
5. **`agent.validate`** (typed, evidence-aware) rejects: non-array JSON fields, non-numeric or duplicate allocations, IDs that are not in
   the retrieved evidence, peer ads, ineligible or foreign scopes, spend above room / scope cap / budget, funding when the
   secondary result fails **or is pending/unavailable**, a pending secondary reported with a pass/fail, an unexplained departure
   from the baseline, an eligible fundable scope left unfunded or under-funded without a stated reason, and funded placements whose
   outcome and secondary reports are not cited. Errors go back to the model (up to 3 attempts; the third uses the first available model in the escalation
   chain below). Each attempt and its validation errors are recorded in the case trace; per-model call counts are in `usage_report.md`. `unallocated_budget_usd` is computed in code as budget − allocations.

## How comparison results are used

Only comparisons with every arm reported by `as_of` are treated as completed. The planner reports both arms' primary and
secondary results with spend and outcome counts, credits a specific creative element only when the test held everything
else fixed (`held_fixed`), and lets a failing secondary limit override a cheaper cost per outcome. Proposed tests state arms,
the varied element, what is held fixed, and the result on both metrics that would switch the plan.

## How the evaluator reviews decisions

`evaluation/main.py` gives one verdict per case in `evaluation/evaluation.md`. It reuses the same retrieval tools as the agent
(so a retrieval bug would be shared); its independent checks are the recomputed metrics, the after-cutoff citation check,
the comparison against worked plans, and the optional LLM judge. The agent's stated reasons (`baseline_deviation`, skips) are read
from its traces and printed with the verdict.
- **Evidence:** cited IDs exist and none was reported after `as_of`; outcome/secondary reports are cited.
- **Reasoning:** reported secondary rates and costs recomputed from the counts; pending results not marked pass/fail; analyzed tests
  have two arms; proposed tests have a decision rule, and a cost estimate when the question gives prices.
- **Decision:** eligibility, spend room, budget, secondary limit, and whether a better passing ad was skipped.
- With `--gold`, allocations are scored against the worked plans (exact match, pair overlap, dollar overlap).
- `--judge` adds an LLM review of whether the rationale and creative claims follow from the evidence (same Gemini key).

FAIL means a hard constraint is broken; WARN marks a soft check to review.

Results:
- Full run (500 scored requests): 500/500 rows, **PASS 477, WARN 23, FAIL 0**. WARNs are soft checks shown per case: 9 "a cheaper passing ad may have been skipped", 6 "no outcome report cited", 5 "question may ask for a test", 2 secondary-rate and 1 cost differences, 1 citation reported after the cutoff. The LLM judge (`--judge`) was run on the 37 samples (`evaluation/sample_evaluation_judge.md`): it flagged 13 rationales, mostly parts of a multi-part question left unanswered; it was not run on the full set.
- Samples (37 published requests): 37/37 allocations exactly match the worked plans; 0 FAIL. Note: three of these sample
  plans are also given to the planner as format examples (never the case's own plan), so the sample score is partly in-distribution;
  the allocation itself is anchored by the deterministic baseline tool, which matches 37/37 on its own.

## Design choices and limits

- **Why a baseline plus an LLM, not the LLM alone:** in early runs the model filled the weaker scope first or stopped at past
  spend (17 exact of the 34 sample rows that first run produced; 3 cases failed then). The arithmetic (rank, cap, room, budget) is exact in code; the LLM handles what code cannot read:
  question-specific instructions, creative restrictions in ad limits, contribution terms, indivisible blocks, A/B reading,
  creative advice and the rationale. It may depart from the baseline only with a stated reason (76 of 500 cases did). The validator checks that a reason is present, not that it is right; about 14 reasons were read by hand and matched the evidence.
- **Why not only a solver:** an optimizer needs every rule as a constraint; many rules arrive as free text in the question or in
  ad-limit notes.
- **Why greedy:** each scope's cap is shared by its ads and ads rarely span many scopes, so best-first filling matched every worked plan;
  it can be suboptimal when caps interact, which is one reason the planner may deviate.
- **One-block questions:** when a question allows "at most one complete block", the tool picks the block with the highest projected outcomes that fits the whole budget, and the validator requires exactly that block (the model had funded two blocks, or picked by rate instead of projected total).
- **Limits:** free-tier quotas (handled by model fallback and resumable runs); wording varies between runs; the evaluator shares
  retrieval code with the agent; media descriptions are cached and not refreshed if a file changes; departure reasons are not machine-verified; the LLM judge was run only on the samples.

## Models, cost, nondeterminism

- Planner: `gemini-3.5-flash-lite` (fallback `gemini-3.1-flash-lite` when a daily free quota is spent). Escalation:
  `gemini-3-flash-preview` → `gemini-3.5-flash` → `gemini-4-hydrogen`. Vision: the same chain, cached per file. In the submitted run escalation was rare (12 calls to `gemini-4-hydrogen`); per-model counts are in `evaluation/usage_report.md`.
- The run used the Gemini free tier, so nothing was billed; `evaluation/usage_report.md` estimates paid-tier cost.
- The model runs at temperature 0.2 (0.4 on repairs), so wording can vary between runs. Allocations are anchored by the
  deterministic tools and validator, so they should vary less than the prose (not measured by a repeat run). Media descriptions are cached.
