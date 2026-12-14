# Ad Budget Allocation Agent

An AI agent that decides **which ads to fund, in which markets, and for how much**, for 500 client budget requests across 30 ad campaigns. Built in 24 hours for **HackerRank Orchestrate (December 2026)**, challenge *"Are the Campaigns Working?"*.

<p align="center"><img src="images/01_cover.png" alt="Cover: 500 requests, 0 failures" width="380"></p>

## Results

| | |
|---|---|
| Requests answered | 500 / 500 |
| Official sample plans matched exactly | 37 / 37 |
| Evaluator verdicts | PASS 477, WARN 23, FAIL 0 |
| Cost | $0 (Gemini free tier) |

## Architecture

```mermaid
flowchart TB
    subgraph IN["Input"]
        REQ["Budget request<br/>case_id, budget_usd, as_of, question"]
        EX["Worked examples<br/>37 official sample plans<br/>(the case's own answer excluded)"]
    end

    subgraph DATA["Evidence layer: 8 SQLite databases"]
        DB1[("Campaign briefs<br/>+ client scopes")]
        DB2[("Dated performance<br/>reports")]
        DB3[("Ad limits, A/B tests,<br/>video segments")]
        DB4[("Ad catalogue<br/>+ image/video files")]
    end

    subgraph TOOLS["tools.py: deterministic retrieval and maths, no LLM"]
        T1["get_brief / get_scopes"]
        T2["get_performance<br/>latest report per ad dated on or before as_of"]
        T3["get_ad_limits / get_ab_tests /<br/>get_video_segments / peer_scopes"]
        T4["funding_candidates<br/>cost per outcome, secondary-limit rate, spend room"]
        T5["scope_rankings + baseline_plan<br/>greedy fill + single-block rule"]
        EV["build_evidence<br/>one JSON evidence pack per request"]
    end

    subgraph VISION["Creative inspection"]
        MED["describe_media<br/>Gemini vision: image contents,<br/>video timeline with timestamps"]
        MC[("media cache<br/>each file described once")]
    end

    subgraph AGENT["agent.py: plan, validate, repair"]
        PL["Planner<br/>Gemini 3.5 Flash Lite<br/>starts from the baseline,<br/>must state a reason to change it"]
        VA{"validate()<br/>JSON schema, budget total,<br/>scope and ad IDs exist,<br/>limits respected, baseline deviation justified"}
        RP["Repair prompt<br/>exact errors + previous answer"]
        ESC["Escalation<br/>stronger Gemini model<br/>on the 3rd attempt"]
        ERR["Case fails loudly<br/>re-run later, never guessed"]
    end

    subgraph OUT["Output and checks"]
        TR[("Trace per case<br/>resumable runs")]
        CSV["output.csv<br/>500 plans"]
        EVAL["evaluation/main.py<br/>PASS / WARN / FAIL per case,<br/>exact match vs 37 samples"]
        USE["usage_report.py<br/>calls, tokens, cost"]
    end

    REQ f1@--> T1
    DB1 --> T1
    DB2 --> T2
    DB3 --> T3
    DB4 --> MED
    T1 f2@--> T2 f3@--> T4
    T3 --> T4
    T4 f4@--> T5 f5@--> EV
    MED <--> MC
    MED --> EV
    EV f6@--> PL
    EX --> PL
    PL f7@--> VA
    VA -- "errors on attempt 1 or 2" --> RP --> PL
    RP -- "attempt 3" --> ESC --> VA
    VA -- "still invalid" --> ERR
    VA f8@-- "valid" --> TR
    TR f9@--> CSV f10@--> EVAL
    TR --> USE

    f1@{ animate: true }
    f2@{ animate: true }
    f3@{ animate: true }
    f4@{ animate: true }
    f5@{ animate: true }
    f6@{ animate: true }
    f7@{ animate: true }
    f8@{ animate: true }
    f9@{ animate: true }
    f10@{ animate: true }

    classDef input fill:#F2F5EF,stroke:#1F2A24,color:#1F2A24,stroke-width:2px
    classDef db fill:#E3ECE0,stroke:#6B7A71,color:#1F2A24,stroke-width:2px
    classDef code fill:#F2F5EF,stroke:#1F2A24,color:#1F2A24,stroke-width:2px
    classDef ai fill:#F2F5EF,stroke:#2B4FA0,color:#2B4FA0,stroke-width:3px
    classDef check fill:#1F2A24,stroke:#1F2A24,color:#E3ECE0,stroke-width:3px
    classDef bad fill:#F2F5EF,stroke:#B8322B,color:#B8322B,stroke-width:2px
    classDef good fill:#E3ECE0,stroke:#1F2A24,color:#1F2A24,stroke-width:3px

    class REQ,EX input
    class DB1,DB2,DB3,DB4,MC db
    class T1,T2,T3,T4,T5,EV code
    class MED,PL,ESC ai
    class VA check
    class RP,ERR bad
    class TR,CSV,EVAL,USE good

    style IN fill:transparent,stroke:#6B7A71,stroke-dasharray:5 5
    style DATA fill:transparent,stroke:#6B7A71,stroke-dasharray:5 5
    style TOOLS fill:transparent,stroke:#6B7A71,stroke-dasharray:5 5
    style VISION fill:transparent,stroke:#2B4FA0,stroke-dasharray:5 5
    style AGENT fill:transparent,stroke:#2B4FA0,stroke-dasharray:5 5
    style OUT fill:transparent,stroke:#6B7A71,stroke-dasharray:5 5
```

**Reading the diagram:** ink outlines are plain code and data (no AI), **blue** outlines are Gemini calls, the solid dark box is the validator gate, and **red** marks rejection paths. The moving dashes trace one request from question to `output.csv`. Use the zoom and pan buttons to explore it.

**Why this shape:** code computes every number before the model sees it, the model only chooses among checked options, and nothing reaches `output.csv` without passing the validator. Reports dated after a request's `as_of` cutoff are never read, so no future data leaks into a decision.

## How it works

1. **Retrieve:** tools read the evidence from SQLite, using only reports dated on or before the request's cutoff (`as_of`).
2. **Compute:** code works out cost per outcome, secondary-limit rates and spend room, then builds a baseline plan.
3. **Look:** Gemini describes each image and video creative once; the descriptions are cached.
4. **Plan:** Gemini reads the question's own rules, starts from the baseline, and may change it only with a stated reason.
5. **Validate:** a strict validator rejects bad plans and sends the exact errors back to the model, up to 3 attempts.
6. **Evaluate:** an evaluator gives every case PASS, WARN or FAIL with reasons.

<table>
<tr>
<td align="center"><img src="images/02_how_it_works.png" alt="How it works" width="240"><br/>How it works</td>
<td align="center"><img src="images/03_real_decision.png" alt="One real decision" width="240"><br/>One real decision</td>
</tr>
<tr>
<td align="center"><img src="images/04_what_it_catches.png" alt="What the validator catches" width="240"><br/>What the validator catches</td>
<td align="center"><img src="images/05_tech_stack.png" alt="Tech stack" width="240"><br/>Tech stack</td>
</tr>
</table>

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
