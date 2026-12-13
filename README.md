# Ad Budget Allocation Agent

An AI agent that decides **which ads to fund, in which markets, and for how much**, for 500 client budget requests across 30 ad campaigns. Built in 24 hours for **HackerRank Orchestrate (December 2026)**, challenge *"Are the Campaigns Working?"*.

![Cover](images/01_cover.png)

## Results

| | |
|---|---|
| Requests answered | 500 / 500 |
| Official sample plans matched exactly | 37 / 37 |
| Evaluator verdicts | PASS 477 · WARN 23 · FAIL 0 |
| Cost | $0 (Gemini free tier) |

## How it works

![How it works](images/02_how_it_works.png)

1. **Retrieve:** tools read the evidence from SQLite, using only reports dated on or before the request's cutoff (`as_of`).
2. **Compute:** code works out cost per outcome, secondary-limit rates and spend room, then builds a baseline plan.
3. **Look:** Gemini describes each image and video creative once; the descriptions are cached.
4. **Plan:** Gemini reads the question's own rules, starts from the baseline, and may change it only with a stated reason.
5. **Validate:** a strict validator rejects bad plans and sends the exact errors back to the model, up to 3 attempts.
6. **Evaluate:** an evaluator gives every case PASS, WARN or FAIL with reasons.

![One real decision](images/03_real_decision.png)
![The validator](images/04_what_it_catches.png)
![Tech stack](images/05_tech_stack.png)

## Run it

The evidence databases belong to HackerRank and are not included here. To run the agent:

1. Clone the challenge repository: https://github.com/interviewstreet/hackerrank-orchestrate-december26
2. Copy this repo's `code/` folder into it.
3. Set `GEMINI_API_KEY` in your environment.
4. Follow [code/README.md](code/README.md) for the exact commands.

## Repository layout

- `code/`: agent, tools, prompts and evaluator. Full design notes and limits are in `code/README.md`.
- `code/evaluation/`: evaluation and usage reports.
- `output.csv`: the agent's 500 answers as submitted.
- `images/`: the slides above.
