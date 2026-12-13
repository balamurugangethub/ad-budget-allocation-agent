# Goldfish review of code/README.md — round 1

Reviewers: design critic (completed), structural (completed), comprehension (completed). Context: problem_statement.md.

## PROPOSE FIX

| # | Finding (merged across reviewers) | Severity | Proposed fix |
|---|---|---|---|
| F1 | No output contract: columns and which fields are JSON never listed (comprehension) | Blocker | Add an "Output" table: the 8 columns and their content |
| F2 | Missing rows on failure vs "one row per request" (design, structural) | Blocker | State the final run's result: 500/500 rows, 0 failures; say a failed case blocks submission and is rerun, never filled by hand |
| F3 | `evaluation.md` never named; full-run command shows no output file (design, structural) | Major | Name it: the full-run command writes `code/evaluation/evaluation.md` by default |
| F4 | Only sample results reported; examples come from the same samples (design, structural) | Major | Add full-run results (PASS 468 / WARN 32 / FAIL 0) and disclose that 3 sample plans are format examples, the case's own never included |
| F5 | Undefined terms: scope, secondary metric/limit, pending vs unavailable, objective, peer (comprehension) | Major | Add a short Glossary |
| F6 | Retry vs escalation chain unclear; which model made a row (design, comprehension) | Major | Say: attempt 3 uses the first available model in the chain; the trace records each call's model; usage_report sums all calls of the final run, retries included |
| F7 | No alternatives / risks section (design, structural) | Major | Add "Design choices and limits": why baseline + LLM over LLM-only or an optimizer; risks: quota, nondeterministic prose, greedy baseline not optimal with interacting caps |
| F8 | Evaluator "independent" claim: it reuses `tools.build_evidence` (design) | Major | Reword honestly: evaluator shares retrieval code; independent parts are the metric recomputation, gold comparison and optional LLM judge |
| F9 | Planner step has no code location (comprehension, structural) | Nit | Name `agent.plan` |
| F10 | FAIL/WARN legend renders inside the list (structural) | Nit | Add blank line |

## CONTEST

| # | Finding | Reason |
|---|---|---|
| C1 | `--requests 500` hardcoded (design) | It is a CLI argument, set to the run size; 500 is the final run |
| C2 | Language check, peer comparability, new-creative briefs not mentioned (design) | Handled in prompts/planner.md (rule 10 etc.); fix F5/F7 will mention them briefly |
| C3 | Validator pushes spending vs "leave unsupported spend unallocated" (design) | Only *fundable* scopes (confirmed pass) must be funded or skipped with a reason; unsupported spend stays unallocated |
| C4 | Section order / path roots / long lines (structural nits) | Cosmetic; partly fixed by new sections |
