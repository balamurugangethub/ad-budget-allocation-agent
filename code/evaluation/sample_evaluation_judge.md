# Evaluation report

- Predictions: `runs_sample.csv` (37 rows) vs `sample_marketing_requests.csv` (37 requests)
- Header matches contract: True; missing cases: none; duplicate cases: none
- Verdicts: PASS 6, WARN 30, FAIL 1
- Worked-plan agreement: exact allocations 37/37, mean pair Jaccard 1.00, mean dollar overlap 1.00

Checks per case: Evidence (IDs exist, in scope, reported by as_of), Reasoning (metrics recomputed from counts, tests use both arms / have decision rules and cost-timing when asked), Decision (eligibility, spend room, budget, secondary limit, best passing candidate per scope). FAIL = a hard constraint broken; WARN = a soft check to review.

### case_01 — PASS
- Allocation: ad_13@scope_29=$110.0, ad_12@scope_110=$55.0; unallocated $15.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_02 — WARN
- Allocation: ad_04@scope_40=$77.0, ad_05@scope_54=$77.0; unallocated $17.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json; ad_05/scope_54 is funded but evidence_refs_json does not cite its reports ['outcome-report_12', 'secondary-report_07']; ad_04/scope_40 is funded but evidence_refs_json does not cite its reports ['outcome-report_32', 'secondary-report_18']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_03 — WARN
- Allocation: ad_06@scope_76=$73.0; unallocated $112.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json; ad_06/scope_76 is funded but evidence_refs_json does not cite its reports ['outcome-report_72', 'secondary-report_40']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_04 — PASS
- Allocation: ad_16@scope_69=$81.0; unallocated $84.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_05 — WARN
- Allocation: ad_23@scope_88=$74.0, ad_21@scope_117=$87.0; unallocated $21.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json; ad_23/scope_88 is funded but evidence_refs_json does not cite its reports ['outcome-report_132', 'secondary-report_73']; ad_21/scope_117 is funded but evidence_refs_json does not cite its reports ['outcome-report_152', 'secondary-report_84']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_06 — WARN
- Allocation: ad_27@scope_02=$74.0, ad_27@scope_104=$86.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_27/scope_02 is funded but evidence_refs_json does not cite its reports ['outcome-report_172']; ad_27/scope_104 is funded but evidence_refs_json does not cite its reports ['outcome-report_188']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_07 — WARN
- Allocation: ad_28@scope_48=$78.0, ad_31@scope_92=$65.0; unallocated $57.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json; ad_31/scope_92 is funded but evidence_refs_json does not cite its reports ['outcome-report_204', 'secondary-report_113']; ad_28/scope_48 is funded but evidence_refs_json does not cite its reports ['outcome-report_220', 'secondary-report_122']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_08 — WARN
- Allocation: ad_36@scope_119=$82.0; unallocated $49.0
- Evidence: ok
- Reasoning: judge: Stress-testing ad_36's return rate with one additional return means 2 returns out of 17 total orders (11.76%), not 16.
- Decision: ad_36/scope_119 is funded but evidence_refs_json does not cite its reports ['outcome-report_236']
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_09 — WARN
- Allocation: ad_38@scope_118=$98.0, ad_40@scope_90=$66.0; unallocated $36.0
- Evidence: no outcome or secondary report cited
- Reasoning: judge: The question requires pulling the actual copy and cost per eligible estimate for the selected variants and showing what they emphasize, but the plan omitted this requirement.
- Decision: evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json; ad_38/scope_118 is funded but evidence_refs_json does not cite its reports ['outcome-report_276', 'secondary-report_153']; ad_40/scope_90 is funded but evidence_refs_json does not cite its reports ['outcome-report_292', 'secondary-report_162']
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_10 — WARN
- Allocation: ad_41@scope_42=$103.0, ad_41@scope_36=$74.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_41/scope_36 is funded but evidence_refs_json does not cite its reports ['outcome-report_324']; ad_41/scope_42 is funded but evidence_refs_json does not cite its reports ['outcome-report_308']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_11 — WARN
- Allocation: ad_47@scope_17=$78.0, ad_48@scope_96=$66.0; unallocated $56.0
- Evidence: ok
- Reasoning: judge: The plan funded ad_48 in the West Coast despite its secondary rate failing the 92% limit in previous delivery reports.
- Decision: ad_47/scope_17 is funded but evidence_refs_json does not cite its reports ['outcome-report_340']; ad_48/scope_96 is funded but evidence_refs_json does not cite its reports ['outcome-report_356']
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_12 — WARN
- Allocation: ad_53@scope_101=$75.0, ad_53@scope_46=$50.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_53/scope_46 is funded but evidence_refs_json does not cite its reports ['outcome-report_372']; ad_53/scope_101 is funded but evidence_refs_json does not cite its reports ['outcome-report_388']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_13 — WARN
- Allocation: none; unallocated $200.0
- Evidence: ok
- Reasoning: judge: The plan failed to identify a Northeast pending candidate to revisit and state what it needs to clear, leaving that part of the question unanswered.
- Decision: ok
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_14 — WARN
- Allocation: ad_60@scope_14=$88.0, ad_59@scope_57=$69.0; unallocated $3.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_60/scope_14 is funded but evidence_refs_json does not cite its reports ['outcome-report_436']; ad_59/scope_57 is funded but evidence_refs_json does not cite its reports ['outcome-report_456']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_15 — WARN
- Allocation: ad_63@scope_99=$70.0; unallocated $101.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_63/scope_99 is funded but evidence_refs_json does not cite its reports ['outcome-report_492']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_16 — WARN
- Allocation: ad_69@scope_93=$30.0, ad_70@scope_121=$89.0, ad_70@scope_93=$45.0; unallocated $36.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json; ad_70/scope_93 is funded but evidence_refs_json does not cite its reports ['outcome-report_512', 'secondary-report_286']; ad_70/scope_121 is funded but evidence_refs_json does not cite its reports ['outcome-report_524', 'secondary-report_292']; ad_69/scope_93 is funded but evidence_refs_json does not cite its reports ['outcome-report_508', 'secondary-report_283']; scope_93: ad_69 beats funded ad_70 on cost_per_outcome and also passes the limit (check the question's override)
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_17 — WARN
- Allocation: ad_73@scope_114=$69.0, ad_71@scope_63=$59.0; unallocated $0.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json; ad_71/scope_63 is funded but evidence_refs_json does not cite its reports ['outcome-report_556', 'secondary-report_310']; ad_73/scope_114 is funded but evidence_refs_json does not cite its reports ['outcome-report_540', 'secondary-report_301']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_18 — PASS
- Allocation: ad_76@scope_12=$78.0, ad_75@scope_122=$68.0; unallocated $54.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_19 — WARN
- Allocation: ad_82@scope_74=$81.0; unallocated $101.0
- Evidence: ok
- Reasoning: judge: The plan fails to answer whether the pending candidate would be worth revisiting if its rate cleared, leaving a required question unanswered.
- Decision: ok
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_20 — WARN
- Allocation: ad_87@scope_09=$74.0, ad_87@scope_34=$94.0; unallocated $23.0
- Evidence: ok
- Reasoning: judge: The agent failed to answer the instruction to show the share of order starts that reached delivery for ad_87 in each approved scope.
- Decision: ad_87/scope_09 is funded but evidence_refs_json does not cite its reports ['outcome-report_656']; ad_87/scope_34 is funded but evidence_refs_json does not cite its reports ['outcome-report_636']
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_21 — PASS
- Allocation: ad_92@scope_68=$99.0, ad_94@scope_08=$55.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- LLM judge: supported=None
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_22 — WARN
- Allocation: ad_99@scope_23=$78.0, ad_100@scope_109=$78.0; unallocated $44.0
- Evidence: ok
- Reasoning: judge: The plan fails to follow the instructions requiring you to check whether install leaders qualify for a first-order buy before allocating funds.
- Decision: ok
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_23 — WARN
- Allocation: ad_103@scope_59=$77.0; unallocated $60.0
- Evidence: ok
- Reasoning: judge: The budget question asked how much of the $137 can go into the available pickup window, but the plan only allocates $77.
- Decision: ad_103/scope_59 is funded but evidence_refs_json does not cite its reports ['outcome-report_760']
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_24 — WARN
- Allocation: ad_107@scope_38=$84.0, ad_108@scope_66=$93.0; unallocated $0.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json; ad_107/scope_38 is funded but evidence_refs_json does not cite its reports ['outcome-report_780', 'secondary-report_435']; ad_108/scope_66 is funded but evidence_refs_json does not cite its reports ['outcome-report_796', 'secondary-report_444']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_25 — WARN
- Allocation: ad_113@scope_94=$65.0; unallocated $106.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_113/scope_94 is funded but evidence_refs_json does not cite its reports ['outcome-report_828']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_26 — WARN
- Allocation: ad_120@scope_70=$25.0, ad_120@scope_113=$87.0, ad_117@scope_70=$50.0; unallocated $0.0
- Evidence: no outcome or secondary report cited
- Reasoning: judge: Allocating $50.0 to ad_117 in Florida exceeds the remaining budget balance of $50.0 after spending $25.0 and $87.0.
- Decision: evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json; ad_117/scope_70 is funded but evidence_refs_json does not cite its reports ['outcome-report_864', 'secondary-report_483']; ad_120/scope_70 is funded but evidence_refs_json does not cite its reports ['outcome-report_860', 'secondary-report_480']; ad_120/scope_113 is funded but evidence_refs_json does not cite its reports ['outcome-report_844', 'secondary-report_471']; scope_70: ad_120 beats funded ad_117 on cost_per_outcome and also passes the limit (check the question's override)
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_27 — WARN
- Allocation: ad_124@scope_26=$84.0, ad_123@scope_07=$86.0; unallocated $27.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: evidence_refs_json cites no outcome-report or secondary-report; cite the reports behind decision_metrics_json; ad_123/scope_07 is funded but evidence_refs_json does not cite its reports ['outcome-report_892', 'secondary-report_498']; ad_124/scope_26 is funded but evidence_refs_json does not cite its reports ['outcome-report_876', 'secondary-report_489']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_28 — WARN
- Allocation: ad_127@scope_81=$76.0, ad_128@scope_22=$78.0; unallocated $23.0
- Evidence: ok
- Reasoning: judge: Ad 128 in scope_22 does not pass the 9% substitution limit; its secondary rate is 17.86%, failing the criterion.
- Decision: ok
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_29 — WARN
- Allocation: ad_132@scope_55=$96.0; unallocated $49.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_132/scope_55 is funded but evidence_refs_json does not cite its reports ['outcome-report_940']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_30 — WARN
- Allocation: ad_137@scope_27=$81.0, ad_135@scope_71=$71.0; unallocated $36.0
- Evidence: ok
- Reasoning: judge: The plan fails to find a contrasting pair of clearing ads at market level as requested in the question.
- Decision: ad_135/scope_71 is funded but evidence_refs_json does not cite its reports ['outcome-report_988']; ad_137/scope_27 is funded but evidence_refs_json does not cite its reports ['outcome-report_972']
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_31 — WARN
- Allocation: ad_139@scope_82=$79.0, ad_139@scope_61=$72.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_139/scope_61 is funded but evidence_refs_json does not cite its reports ['outcome-report_1020']; ad_139/scope_82 is funded but evidence_refs_json does not cite its reports ['outcome-report_1004']
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_32 — PASS
- Allocation: ad_102@scope_123=$40.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_33 — PASS
- Allocation: ad_85@scope_124=$50.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_34 — WARN
- Allocation: none; unallocated $0.0
- Evidence: ok
- Reasoning: judge: The proposed change credits segment 00:04–00:07, but the comparison cites segment 00:03–00:04 for the metrics.
- Decision: ok
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_35 — WARN
- Allocation: ad_76@scope_126=$50.0; unallocated $20.0
- Evidence: ok
- Reasoning: ok
- Decision: scope_126: ad_75 beats funded ad_76 on cost_per_outcome and also passes the limit (check the question's override)
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_636 — FAIL
- Allocation: ad_139@scope_327=$90.0; unallocated $60.0
- Evidence: ok
- Reasoning: ok
- Decision: the question gives test prices: each proposed comparison needs numeric estimated_cost_usd (both arms + one-time fees), compared with the budget left after the rollout, plus feasible true/false
- LLM judge: supported=True
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_637 — WARN
- Allocation: ad_139@scope_328=$120.0; unallocated $30.0
- Evidence: ok
- Reasoning: judge: The plan omitted the requested two-arm verification-message test budget calculation, arm affordability, and shortfall against the $25 minimum.
- Decision: ok
- LLM judge: supported=False
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0
