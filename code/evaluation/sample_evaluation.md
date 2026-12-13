# Evaluation report

- Predictions: `runs_sample.csv` (37 rows) vs `sample_marketing_requests.csv` (37 requests)
- Header matches contract: True; missing cases: none; duplicate cases: none
- Verdicts: PASS 13, WARN 24, FAIL 0
- Worked-plan agreement: exact allocations 37/37, mean pair Jaccard 1.00, mean dollar overlap 1.00

Checks per case: Evidence (IDs exist, in scope, reported by as_of), Reasoning (metrics recomputed from counts, tests use both arms / have decision rules and cost-timing when asked), Decision (eligibility, spend room, budget, secondary limit, best passing candidate per scope). FAIL = a hard constraint broken; WARN = a soft check to review.

### case_01 — PASS
- Allocation: ad_13@scope_29=$110.0, ad_12@scope_110=$55.0; unallocated $15.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_02 — WARN
- Allocation: ad_04@scope_40=$77.0, ad_05@scope_54=$77.0; unallocated $17.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ad_04/scope_40 is funded but evidence_refs_json does not cite its reports ['outcome-report_32', 'secondary-report_18']; ad_05/scope_54 is funded but evidence_refs_json does not cite its reports ['outcome-report_12', 'secondary-report_07']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_03 — WARN
- Allocation: ad_06@scope_76=$73.0; unallocated $112.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ad_06/scope_76 is funded but evidence_refs_json does not cite its reports ['outcome-report_72', 'secondary-report_40']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_04 — PASS
- Allocation: ad_16@scope_69=$81.0; unallocated $84.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_05 — WARN
- Allocation: ad_23@scope_88=$74.0, ad_21@scope_117=$87.0; unallocated $21.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ad_23/scope_88 is funded but evidence_refs_json does not cite its reports ['outcome-report_132', 'secondary-report_73']; ad_21/scope_117 is funded but evidence_refs_json does not cite its reports ['outcome-report_152', 'secondary-report_84']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_06 — WARN
- Allocation: ad_27@scope_02=$74.0, ad_27@scope_104=$86.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_27/scope_104 is funded but evidence_refs_json does not cite its reports ['outcome-report_188']; ad_27/scope_02 is funded but evidence_refs_json does not cite its reports ['outcome-report_172']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_07 — WARN
- Allocation: ad_28@scope_48=$78.0, ad_31@scope_92=$65.0; unallocated $57.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ad_31/scope_92 is funded but evidence_refs_json does not cite its reports ['outcome-report_204', 'secondary-report_113']; ad_28/scope_48 is funded but evidence_refs_json does not cite its reports ['outcome-report_220', 'secondary-report_122']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_08 — WARN
- Allocation: ad_36@scope_119=$82.0; unallocated $49.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_36/scope_119 is funded but evidence_refs_json does not cite its reports ['outcome-report_236']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_09 — WARN
- Allocation: ad_38@scope_118=$98.0, ad_40@scope_90=$66.0; unallocated $36.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ad_38/scope_118 is funded but evidence_refs_json does not cite its reports ['outcome-report_276', 'secondary-report_153']; ad_40/scope_90 is funded but evidence_refs_json does not cite its reports ['outcome-report_292', 'secondary-report_162']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_10 — WARN
- Allocation: ad_41@scope_42=$103.0, ad_41@scope_36=$74.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_41/scope_36 is funded but evidence_refs_json does not cite its reports ['outcome-report_324']; ad_41/scope_42 is funded but evidence_refs_json does not cite its reports ['outcome-report_308']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_11 — WARN
- Allocation: ad_47@scope_17=$78.0, ad_48@scope_96=$66.0; unallocated $56.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_47/scope_17 is funded but evidence_refs_json does not cite its reports ['outcome-report_340']; ad_48/scope_96 is funded but evidence_refs_json does not cite its reports ['outcome-report_356']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_12 — WARN
- Allocation: ad_53@scope_101=$75.0, ad_53@scope_46=$50.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_53/scope_101 is funded but evidence_refs_json does not cite its reports ['outcome-report_388']; ad_53/scope_46 is funded but evidence_refs_json does not cite its reports ['outcome-report_372']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_13 — PASS
- Allocation: none; unallocated $200.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_14 — WARN
- Allocation: ad_60@scope_14=$88.0, ad_59@scope_57=$69.0; unallocated $3.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_60/scope_14 is funded but evidence_refs_json does not cite its reports ['outcome-report_436']; ad_59/scope_57 is funded but evidence_refs_json does not cite its reports ['outcome-report_456']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_15 — WARN
- Allocation: ad_63@scope_99=$70.0; unallocated $101.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_63/scope_99 is funded but evidence_refs_json does not cite its reports ['outcome-report_492']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_16 — WARN
- Allocation: ad_69@scope_93=$30.0, ad_70@scope_121=$89.0, ad_70@scope_93=$45.0; unallocated $36.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ad_70/scope_121 is funded but evidence_refs_json does not cite its reports ['outcome-report_524', 'secondary-report_292']; ad_69/scope_93 is funded but evidence_refs_json does not cite its reports ['outcome-report_508', 'secondary-report_283']; ad_70/scope_93 is funded but evidence_refs_json does not cite its reports ['outcome-report_512', 'secondary-report_286']; scope_93: ad_69 beats funded ad_70 on cost_per_outcome and also passes the limit (check the question's override)
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_17 — WARN
- Allocation: ad_73@scope_114=$69.0, ad_71@scope_63=$59.0; unallocated $0.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ad_71/scope_63 is funded but evidence_refs_json does not cite its reports ['outcome-report_556', 'secondary-report_310']; ad_73/scope_114 is funded but evidence_refs_json does not cite its reports ['outcome-report_540', 'secondary-report_301']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_18 — PASS
- Allocation: ad_76@scope_12=$78.0, ad_75@scope_122=$68.0; unallocated $54.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_19 — PASS
- Allocation: ad_82@scope_74=$81.0; unallocated $101.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_20 — WARN
- Allocation: ad_87@scope_09=$74.0, ad_87@scope_34=$94.0; unallocated $23.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_87/scope_09 is funded but evidence_refs_json does not cite its reports ['outcome-report_656']; ad_87/scope_34 is funded but evidence_refs_json does not cite its reports ['outcome-report_636']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_21 — PASS
- Allocation: ad_92@scope_68=$99.0, ad_94@scope_08=$55.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_22 — PASS
- Allocation: ad_99@scope_23=$78.0, ad_100@scope_109=$78.0; unallocated $44.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_23 — WARN
- Allocation: ad_103@scope_59=$77.0; unallocated $60.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_103/scope_59 is funded but evidence_refs_json does not cite its reports ['outcome-report_760']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_24 — WARN
- Allocation: ad_107@scope_38=$84.0, ad_108@scope_66=$93.0; unallocated $0.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ad_108/scope_66 is funded but evidence_refs_json does not cite its reports ['outcome-report_796', 'secondary-report_444']; ad_107/scope_38 is funded but evidence_refs_json does not cite its reports ['outcome-report_780', 'secondary-report_435']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_25 — WARN
- Allocation: ad_113@scope_94=$65.0; unallocated $106.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_113/scope_94 is funded but evidence_refs_json does not cite its reports ['outcome-report_828']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_26 — WARN
- Allocation: ad_120@scope_70=$25.0, ad_120@scope_113=$87.0, ad_117@scope_70=$50.0; unallocated $0.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ad_120/scope_113 is funded but evidence_refs_json does not cite its reports ['outcome-report_844', 'secondary-report_471']; ad_117/scope_70 is funded but evidence_refs_json does not cite its reports ['outcome-report_864', 'secondary-report_483']; ad_120/scope_70 is funded but evidence_refs_json does not cite its reports ['outcome-report_860', 'secondary-report_480']; scope_70: ad_120 beats funded ad_117 on cost_per_outcome and also passes the limit (check the question's override)
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_27 — WARN
- Allocation: ad_124@scope_26=$84.0, ad_123@scope_07=$86.0; unallocated $27.0
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ad_124/scope_26 is funded but evidence_refs_json does not cite its reports ['outcome-report_876', 'secondary-report_489']; ad_123/scope_07 is funded but evidence_refs_json does not cite its reports ['outcome-report_892', 'secondary-report_498']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_28 — PASS
- Allocation: ad_127@scope_81=$76.0, ad_128@scope_22=$78.0; unallocated $23.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_29 — WARN
- Allocation: ad_132@scope_55=$96.0; unallocated $49.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_132/scope_55 is funded but evidence_refs_json does not cite its reports ['outcome-report_940']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_30 — WARN
- Allocation: ad_137@scope_27=$81.0, ad_135@scope_71=$71.0; unallocated $36.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_135/scope_71 is funded but evidence_refs_json does not cite its reports ['outcome-report_988']; ad_137/scope_27 is funded but evidence_refs_json does not cite its reports ['outcome-report_972']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_31 — WARN
- Allocation: ad_139@scope_82=$79.0, ad_139@scope_61=$72.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ad_139/scope_61 is funded but evidence_refs_json does not cite its reports ['outcome-report_1020']; ad_139/scope_82 is funded but evidence_refs_json does not cite its reports ['outcome-report_1004']
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_32 — PASS
- Allocation: ad_102@scope_123=$40.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_33 — PASS
- Allocation: ad_85@scope_124=$50.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_34 — PASS
- Allocation: none; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_35 — WARN
- Allocation: ad_76@scope_126=$50.0; unallocated $20.0
- Evidence: ok
- Reasoning: ok
- Decision: scope_126: ad_75 beats funded ad_76 on cost_per_outcome and also passes the limit (check the question's override)
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_636 — PASS
- Allocation: ad_139@scope_327=$90.0; unallocated $60.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0

### case_637 — PASS
- Allocation: ad_139@scope_328=$120.0; unallocated $30.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
- vs worked plan: exact=True pair_jaccard=1.0 dollar_overlap=1.0
