# Evaluation report

- Predictions: `output.csv` (500 rows) vs `marketing_requests.csv` (500 requests)
- Header matches contract: True; missing cases: none; duplicate cases: none
- Verdicts: PASS 477, WARN 23, FAIL 0

Checks per case: Evidence (IDs exist, in scope, reported by as_of), Reasoning (metrics recomputed from counts, tests use both arms / have decision rules and cost-timing when asked), Decision (eligibility, spend room, budget, secondary limit, best passing candidate per scope). FAIL = a hard constraint broken; WARN = a soft check to review.

### case_36 — PASS
- Allocation: ad_09@scope_1379=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_37 — PASS
- Allocation: ad_98@scope_655=$65.0, ad_98@scope_656=$35.0; unallocated $30.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_38 — PASS
- Allocation: none; unallocated $145.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_41 — PASS
- Allocation: ad_147@scope_140=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_43 — PASS
- Allocation: ad_41@scope_333=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_44 — PASS
- Allocation: ad_50@scope_1380=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_46 — WARN
- Allocation: ad_58@scope_1082=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ad_58/scope_1082: secondary 9.8 vs recomputed 10.42
- Decision: ok

### case_47 — PASS
- Allocation: ad_162@scope_177=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_48 — PASS
- Allocation: ad_160@scope_173=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_49 — PASS
- Allocation: ad_72@scope_666=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_50 — PASS
- Allocation: ad_01@scope_287=$47.0, ad_05@scope_288=$68.0; unallocated $51.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_52 — PASS
- Allocation: ad_71@scope_191=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_54 — PASS
- Allocation: ad_41@scope_336=$150.0; unallocated $10.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_55 — WARN
- Allocation: ad_47@scope_338=$60.0, ad_46@scope_338=$60.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: scope_338: ad_47 beats funded ad_46 on cost_per_outcome and also passes the limit (check the question's override)

### case_57 — PASS
- Allocation: ad_28@scope_1085=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_58 — PASS
- Allocation: ad_131@scope_241=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_59 — PASS
- Allocation: ad_101@scope_340=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_60 — PASS
- Allocation: ad_71@scope_343=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_61 — PASS
- Allocation: ad_63@scope_1087=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_62 — PASS
- Allocation: ad_136@scope_675=$62.0; unallocated $63.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_63 — PASS
- Allocation: ad_28@scope_345=$131.0; unallocated $14.0
- Departs from tool baseline because: question limits the buy to one complete block; ad_28 has higher projected outcomes (15 vs 9)
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_64 — PASS
- Allocation: ad_131@scope_1089=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_65 — PASS
- Allocation: ad_58@scope_347=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_67 — PASS
- Allocation: ad_124@scope_349=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_68 — PASS
- Allocation: ad_92@scope_1092=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_70 — WARN
- Allocation: ad_93@scope_351=$62.0; unallocated $63.0
- Evidence: ok
- Reasoning: ok
- Decision: scope_351: ad_92 beats funded ad_93 on cost_per_outcome and also passes the limit (check the question's override)

### case_71 — PASS
- Allocation: ad_201@scope_1094=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_72 — PASS
- Allocation: ad_85@scope_1097=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_73 — PASS
- Allocation: ad_135@scope_1100=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_74 — WARN
- Allocation: ad_128@scope_352=$80.0; unallocated $80.0
- Evidence: ok
- Reasoning: ok
- Decision: scope_352: ad_127 beats funded ad_128 on cost_per_outcome and also passes the limit (check the question's override)

### case_75 — PASS
- Allocation: ad_54@scope_1102=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_76 — PASS
- Allocation: ad_23@scope_353=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_77 — PASS
- Allocation: ad_158@scope_167=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_78 — PASS
- Allocation: ad_219@scope_1104=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_80 — PASS
- Allocation: ad_178@scope_221=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_81 — PASS
- Allocation: ad_123@scope_355=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_82 — PASS
- Allocation: ad_135@scope_1381=$72.0, ad_136@scope_1382=$53.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_83 — PASS
- Allocation: ad_76@scope_356=$77.0; unallocated $78.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_85 — PASS
- Allocation: ad_97@scope_213=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_86 — PASS
- Allocation: ad_208@scope_1106=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_87 — WARN
- Allocation: none; unallocated $130.0
- Departs from tool baseline because: Ad_12 is excluded from receiving additional funding because its spend room is fully exhausted by ad-limit_77, and ad_13 lacks the required confirmed outcomes.
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ok

### case_88 — PASS
- Allocation: ad_01@scope_289=$81.0, ad_05@scope_290=$68.0; unallocated $17.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_89 — PASS
- Allocation: ad_33@scope_154=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_90 — PASS
- Allocation: ad_09@scope_683=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_91 — PASS
- Allocation: ad_58@scope_313=$83.0, ad_61@scope_314=$64.0; unallocated $27.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_93 — WARN
- Allocation: ad_214@scope_1108=$155.0; unallocated $0.0
- Departs from tool baseline because: Deviated from baseline (which selected ad_215 based purely on numerical cost per outcome) to comply with ad-limit_903 requiring the dark device hero version (ad_214).
- Evidence: ok
- Reasoning: ok
- Decision: scope_1108: ad_215 beats funded ad_214 on cost_per_outcome and also passes the limit (check the question's override)

### case_94 — PASS
- Allocation: ad_71@scope_692=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_99 — PASS
- Allocation: ad_67@scope_1111=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_100 — PASS
- Allocation: ad_127@scope_1383=$75.0, ad_128@scope_1384=$85.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_101 — WARN
- Allocation: ad_102@scope_1113=$135; unallocated $0.0
- Departs from tool baseline because: Switched Los Angeles (scope_1113) from baseline ad_101 to ad_102 because in-force store ops limits (ad-limit_650, ad-limit_653) exclude two-drink and matcha creatives and the vision descriptions show ad_101 features two matcha cups while ad_102 features the approved single cocoa-topped Da Hong Pao cup with an ingredient inset.
- Evidence: ad-limit_651 was reported 2026-07-25, after as_of 2026-07-24; ad-limit_654 was reported 2026-07-25, after as_of 2026-07-24
- Reasoning: ok
- Decision: ok

### case_102 — PASS
- Allocation: ad_13@scope_361=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_103 — PASS
- Allocation: ad_55@scope_1115=$108.0; unallocated $22.0
- Departs from tool baseline because: Deviated from baseline by selecting ad_55 instead of ad_54 based on the review's artwork and CTA requirements specified in the ad limits.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_106 — PASS
- Allocation: ad_117@scope_1118=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_107 — PASS
- Allocation: ad_156@scope_160=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_109 — PASS
- Allocation: ad_61@scope_366=$67.0; unallocated $68.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_111 — PASS
- Allocation: ad_140@scope_370=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_112 — PASS
- Allocation: ad_172@scope_204=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_113 — PASS
- Allocation: ad_58@scope_311=$45.0, ad_61@scope_312=$64.0; unallocated $65.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_114 — PASS
- Allocation: ad_81@scope_372=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_115 — PASS
- Allocation: ad_09@scope_704=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_116 — PASS
- Allocation: ad_71@scope_374=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_117 — PASS
- Allocation: ad_21@scope_706=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_118 — PASS
- Allocation: ad_38@scope_376=$77.0; unallocated $78.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_119 — PASS
- Allocation: ad_55@scope_377=$65.0; unallocated $65.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_121 — PASS
- Allocation: ad_92@scope_319=$52.0, ad_93@scope_320=$70.0; unallocated $62.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_122 — PASS
- Allocation: ad_102@scope_325=$68.0, ad_101@scope_326=$71.0; unallocated $37.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_123 — PASS
- Allocation: ad_176@scope_217=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_124 — WARN
- Allocation: ad_114@scope_381=$72.0, ad_113@scope_381=$73.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: scope_381: ad_114 beats funded ad_113 on cost_per_outcome and also passes the limit (check the question's override)

### case_126 — PASS
- Allocation: ad_199@scope_1120=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_127 — PASS
- Allocation: ad_197@scope_1122=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_128 — PASS
- Allocation: ad_09@scope_133=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_129 — PASS
- Allocation: ad_25@scope_383=$70.0; unallocated $70.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_131 — PASS
- Allocation: ad_09@scope_1125=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_132 — PASS
- Allocation: ad_09@scope_1127=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_133 — PASS
- Allocation: ad_54@scope_1130=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_134 — PASS
- Allocation: ad_148@scope_142=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_135 — PASS
- Allocation: ad_61@scope_384=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_138 — PASS
- Allocation: ad_21@scope_295=$58.0, ad_23@scope_296=$77.0; unallocated $46.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_139 — PASS
- Allocation: ad_42@scope_386=$80.0; unallocated $80.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_140 — PASS
- Allocation: ad_113@scope_1133=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_141 — PASS
- Allocation: ad_101@scope_387=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_142 — PASS
- Allocation: ad_127@scope_1136=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_143 — PASS
- Allocation: ad_113@scope_1385=$82.0, ad_114@scope_1386=$63.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_145 — PASS
- Allocation: ad_92@scope_389=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_147 — PASS
- Allocation: ad_55@scope_391=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_148 — PASS
- Allocation: ad_47@scope_722=$60.0; unallocated $60.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_149 — PASS
- Allocation: ad_131@scope_393=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_150 — PASS
- Allocation: ad_50@scope_723=$62.0, ad_51@scope_724=$35.0; unallocated $28.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_151 — PASS
- Allocation: ad_124@scope_394=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_152 — PASS
- Allocation: ad_33@scope_1139=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_153 — PASS
- Allocation: ad_54@scope_309=$80.0, ad_55@scope_310=$73.0; unallocated $43.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_155 — PASS
- Allocation: ad_123@scope_398=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_156 — PASS
- Allocation: ad_09@scope_725=$62.0, ad_11@scope_726=$35.0; unallocated $28.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_157 — PASS
- Allocation: ad_97@scope_1141=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_158 — PASS
- Allocation: ad_124@scope_1387=$155.0; unallocated $0.0
- Departs from tool baseline because: The baseline plan ranked by cost-per-outcome (raw count or cost per outcome), but the question requires maximizing net value using the published signed contribution terms ($22 per unit for ad_123 vs $25 for ad_124).
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_160 — PASS
- Allocation: ad_21@scope_1144=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_161 — PASS
- Allocation: ad_92@scope_208=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_162 — PASS
- Allocation: ad_75@scope_1146=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_164 — PASS
- Allocation: ad_01@scope_400=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_165 — PASS
- Allocation: ad_135@scope_1388=$72.0, ad_136@scope_1389=$53.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_166 — PASS
- Allocation: ad_179@scope_223=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_168 — PASS
- Allocation: ad_29@scope_404=$72.0; unallocated $73.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_169 — PASS
- Allocation: ad_47@scope_733=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_170 — PASS
- Allocation: ad_107@scope_1149=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_171 — PASS
- Allocation: ad_68@scope_1151=$145.0; unallocated $0.0
- Departs from tool baseline because: Placement approval requires the shipped creative to use weekend retailer availability multipack video (ad_68), deviating from the pure cost-ranked baseline tie.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_172 — WARN
- Allocation: ad_76@scope_406=$77.0, ad_75@scope_406=$78.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: scope_406: ad_76 beats funded ad_75 on cost_per_outcome and also passes the limit (check the question's override)

### case_173 — PASS
- Allocation: ad_68@scope_736=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_175 — PASS
- Allocation: ad_140@scope_742=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_176 — PASS
- Allocation: ad_41@scope_1154=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_177 — PASS
- Allocation: ad_50@scope_408=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_178 — PASS
- Allocation: ad_46@scope_744=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_179 — PASS
- Allocation: none; unallocated $125.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_180 — PASS
- Allocation: ad_50@scope_411=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_182 — PASS
- Allocation: ad_54@scope_307=$60.0, ad_55@scope_308=$73.0; unallocated $63.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_183 — PASS
- Allocation: ad_50@scope_749=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_184 — PASS
- Allocation: ad_169@scope_196=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_188 — PASS
- Allocation: ad_33@scope_1156=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_189 — PASS
- Allocation: ad_139@scope_415=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_190 — PASS
- Allocation: ad_102@scope_1159=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_191 — PASS
- Allocation: ad_118@scope_757=$75.0; unallocated $75.0
- Departs from tool baseline because: Ad limit for scope_756 (ad_117) reduced to 0.0 due to updated local stock availability.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_192 — PASS
- Allocation: ad_201@scope_1161=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_193 — PASS
- Allocation: ad_102@scope_1164=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_195 — PASS
- Allocation: ad_127@scope_1390=$60.0, ad_128@scope_1391=$90.0; unallocated $10.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_196 — PASS
- Allocation: ad_170@scope_198=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_197 — PASS
- Allocation: ad_76@scope_417=$142.0; unallocated $13.0
- Departs from tool baseline because: the question allows at most one complete block: fund exactly one ad x scope at its full signed amount (its spend_room_usd), choosing the block with the better projected result
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_198 — PASS
- Allocation: ad_81@scope_1167=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_199 — PASS
- Allocation: ad_51@scope_419=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_200 — PASS
- Allocation: ad_81@scope_200=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_201 — PASS
- Allocation: ad_41@scope_760=$80.0, ad_42@scope_761=$35.0; unallocated $45.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_202 — PASS
- Allocation: ad_09@scope_421=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_205 — PASS
- Allocation: ad_63@scope_1392=$65.0, ad_64@scope_1393=$75.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_207 — PASS
- Allocation: ad_131@scope_1394=$70.0, ad_132@scope_1395=$50.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_208 — PASS
- Allocation: ad_28@scope_766=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_209 — PASS
- Allocation: ad_55@scope_425=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_210 — PASS
- Allocation: ad_136@scope_427=$62.0; unallocated $63.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_211 — PASS
- Allocation: ad_51@scope_770=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_212 — PASS
- Allocation: ad_123@scope_772=$77.0, ad_124@scope_773=$35.0; unallocated $43.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_213 — PASS
- Allocation: ad_58@scope_774=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_214 — PASS
- Allocation: ad_86@scope_778=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_215 — PASS
- Allocation: ad_82@scope_781=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_216 — PASS
- Allocation: ad_195@scope_1169=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_217 — PASS
- Allocation: ad_131@scope_1172=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_218 — PASS
- Allocation: ad_81@scope_429=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_219 — PASS
- Allocation: ad_13@scope_137=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_221 — PASS
- Allocation: ad_139@scope_1396=$75.0, ad_140@scope_1397=$55.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_222 — PASS
- Allocation: ad_50@scope_171=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_224 — PASS
- Allocation: ad_97@scope_1398=$45.0, ad_98@scope_1399=$75.0; unallocated $10.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_225 — PASS
- Allocation: ad_71@scope_432=$75.0; unallocated $75.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_226 — PASS
- Allocation: ad_76@scope_433=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_227 — PASS
- Allocation: ad_124@scope_435=$77.0; unallocated $78.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_228 — PASS
- Allocation: ad_199@scope_1174=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_229 — PASS
- Allocation: ad_21@scope_1177=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_231 — PASS
- Allocation: none; unallocated $140.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_232 — PASS
- Allocation: ad_101@scope_440=$67.0; unallocated $68.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_233 — PASS
- Allocation: ad_28@scope_301=$96.0, ad_29@scope_302=$75.0; unallocated $44.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_234 — PASS
- Allocation: ad_114@scope_788=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_235 — PASS
- Allocation: ad_55@scope_442=$65.0; unallocated $65.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_236 — PASS
- Allocation: ad_12@scope_1179=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_237 — WARN
- Allocation: ad_23@scope_1181=$135.0; unallocated $0.0
- Departs from tool baseline because: Switched from baseline ad_21 to ad_23 based on ad-limit production instructions requiring the silent graphic cut.
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ok

### case_238 — PASS
- Allocation: ad_97@scope_444=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_240 — PASS
- Allocation: ad_135@scope_1184=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_241 — PASS
- Allocation: ad_210@scope_1186=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_242 — PASS
- Allocation: ad_97@scope_1188=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_243 — PASS
- Allocation: ad_123@scope_447=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_244 — PASS
- Allocation: ad_150@scope_146=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_245 — PASS
- Allocation: ad_33@scope_449=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_246 — PASS
- Allocation: ad_207@scope_1190=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_247 — PASS
- Allocation: ad_132@scope_451=$107.0; unallocated $13.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_249 — PASS
- Allocation: ad_193@scope_792=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_250 — PASS
- Allocation: ad_161@scope_175=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_251 — PASS
- Allocation: ad_183@scope_235=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_253 — PASS
- Allocation: ad_67@scope_453=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_254 — PASS
- Allocation: ad_128@scope_454=$80.0; unallocated $80.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_255 — PASS
- Allocation: ad_61@scope_798=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_256 — PASS
- Allocation: ad_86@scope_800=$60.0, ad_86@scope_801=$35.0; unallocated $25.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_257 — PASS
- Allocation: ad_63@scope_1192=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_258 — PASS
- Allocation: ad_108@scope_802=$70.0, ad_108@scope_803=$35.0; unallocated $35.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_260 — PASS
- Allocation: ad_47@scope_457=$60.0; unallocated $60.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_261 — PASS
- Allocation: ad_05@scope_804=$60.0, ad_05@scope_805=$35.0; unallocated $25.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_263 — PASS
- Allocation: ad_61@scope_459=$67.0; unallocated $68.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_264 — PASS
- Allocation: ad_24@scope_1400=$80.0, ad_25@scope_1401=$60.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_265 — PASS
- Allocation: ad_33@scope_808=$75.0, ad_34@scope_809=$35.0; unallocated $40.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_266 — PASS
- Allocation: ad_54@scope_810=$65.0, ad_55@scope_811=$35.0; unallocated $30.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_267 — PASS
- Allocation: ad_47@scope_1194=$120.0; unallocated $0.0
- Departs from tool baseline because: Placement approval instruction requires the shipped creative to use the cost and capacity sizing guide message, making ad_47 the correct choice over ad_46.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_268 — PASS
- Allocation: ad_203@scope_1196=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_270 — PASS
- Allocation: ad_102@scope_812=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_272 — PASS
- Allocation: ad_11@scope_463=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_273 — PASS
- Allocation: ad_50@scope_1199=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_274 — PASS
- Allocation: ad_01@scope_1202=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_275 — PASS
- Allocation: ad_76@scope_257=$130.0; unallocated $25.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_276 — PASS
- Allocation: ad_46@scope_1204=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_277 — PASS
- Allocation: ad_139@scope_1207=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_281 — PASS
- Allocation: ad_136@scope_469=$62.0; unallocated $63.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_282 — PASS
- Allocation: none; unallocated $150.0
- Departs from tool baseline because: Baseline allocation changed to unallocated because net value calculations for both reservation options fail to deliver positive net value under the specified reservation terms.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_283 — PASS
- Allocation: ad_41@scope_1210=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_285 — PASS
- Allocation: ad_123@scope_1213=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_287 — PASS
- Allocation: ad_72@scope_1216=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_288 — PASS
- Allocation: ad_28@scope_1220=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_289 — PASS
- Allocation: ad_136@scope_822=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_290 — PASS
- Allocation: ad_128@scope_825=$80.0; unallocated $80.0
- Departs from tool baseline because: Updated spend allocation to reflect operational ad-limit restrictions (ad-limit_253 reducing scope_824 capacity to $0.0 and ad-limit_255 capping scope_825 at $80.0).
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_291 — PASS
- Allocation: none; unallocated $160.0
- Departs from tool baseline because: The baseline allocated the full budget to ad_127, but net value calculations show that both candidates result in negative net value under the requested reservation price and incentive terms, requiring zero allocation.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_293 — PASS
- Allocation: ad_13@scope_291=$62.0, ad_12@scope_292=$58.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_294 — PASS
- Allocation: ad_152@scope_150=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_295 — PASS
- Allocation: ad_01@scope_828=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_296 — PASS
- Allocation: ad_124@scope_1402=$155; unallocated $0.0
- Departs from tool baseline because: Deviated from the baseline allocation (which ranked by cost-per-outcome / raw volume and selected ad_123) because the question specifically mandates maximizing net contribution using the published signed contribution per qualifying unit ($25 for ad_124 vs $18 for ad_123).
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_297 — PASS
- Allocation: ad_127@scope_831=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_298 — PASS
- Allocation: ad_34@scope_477=$75.0; unallocated $75.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_299 — PASS
- Allocation: ad_135@scope_478=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_300 — PASS
- Allocation: ad_107@scope_1223=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_302 — PASS
- Allocation: ad_117@scope_229=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_303 — PASS
- Allocation: ad_33@scope_1225=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_304 — PASS
- Allocation: ad_123@scope_1227=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_305 — WARN
- Allocation: ad_212@scope_1229=$120.0; unallocated $0.0
- Departs from tool baseline because: Deviated from baseline (which selected ad_213) to follow the signed trafficking handoff in ad-limit_891 requiring the specific ad asset and caption package for this placement.
- Evidence: ok
- Reasoning: ok
- Decision: scope_1229: ad_213 beats funded ad_212 on cost_per_outcome and also passes the limit (check the question's override)

### case_306 — PASS
- Allocation: ad_63@scope_1232=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_307 — PASS
- Allocation: ad_42@scope_480=$151.0; unallocated $9.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_308 — PASS
- Allocation: ad_131@scope_482=$112.0; unallocated $8.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_309 — PASS
- Allocation: ad_38@scope_484=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_311 — PASS
- Allocation: ad_132@scope_486=$60.0; unallocated $60.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_312 — PASS
- Allocation: ad_67@scope_838=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_313 — PASS
- Allocation: ad_81@scope_1403=$75.0, ad_82@scope_1404=$85.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_314 — PASS
- Allocation: ad_139@scope_1235=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_315 — PASS
- Allocation: ad_117@scope_487=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_316 — PASS
- Allocation: ad_25@scope_843=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_317 — PASS
- Allocation: ad_151@scope_148=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_318 — PASS
- Allocation: ad_154@scope_156=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_319 — WARN
- Allocation: ad_37@scope_1405=$72.0, ad_38@scope_1406=$83.0; unallocated $0.0
- Evidence: ok
- Reasoning: question asks for a test but none is proposed
- Decision: ok

### case_320 — WARN
- Allocation: ad_117@scope_1407=$55.0, ad_118@scope_1408=$85.0; unallocated $10.0
- Evidence: ok
- Reasoning: question asks for a test but none is proposed
- Decision: ok

### case_322 — PASS
- Allocation: ad_102@scope_488=$135.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_323 — PASS
- Allocation: ad_01@scope_490=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_325 — PASS
- Allocation: ad_46@scope_1238=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_326 — PASS
- Allocation: ad_61@scope_1240=$135; unallocated $0.0
- Departs from tool baseline because: The baseline plan was updated to select ad 61 instead of ad 58 to comply with the specific creative requirement for a scheduling checklist mentioned in the request.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_327 — PASS
- Allocation: ad_86@scope_492=$60.0; unallocated $60.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_328 — PASS
- Allocation: ad_117@scope_1409=$70.0, ad_118@scope_1410=$80.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_329 — PASS
- Allocation: ad_72@scope_493=$150; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_330 — PASS
- Allocation: ad_21@scope_848=$67.0, ad_23@scope_849=$35.0; unallocated $33.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_331 — PASS
- Allocation: ad_85@scope_1243=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_332 — PASS
- Allocation: ad_46@scope_1411=$70.0, ad_47@scope_1412=$50.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_333 — PASS
- Allocation: ad_72@scope_1413=$85.0, ad_71@scope_1414=$65.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_334 — PASS
- Allocation: ad_23@scope_850=$67.0, ad_23@scope_851=$35.0; unallocated $33.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_335 — PASS
- Allocation: ad_34@scope_853=$75; unallocated $75.0
- Departs from tool baseline because: Followed baseline plan for scope_853; scope_852 was excluded due to updated ad-limit_283.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_336 — PASS
- Allocation: ad_63@scope_1246=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_337 — PASS
- Allocation: ad_149@scope_144=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_339 — PASS
- Allocation: ad_50@scope_498=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_340 — PASS
- Allocation: ad_113@scope_854=$145; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_342 — PASS
- Allocation: ad_101@scope_860=$135; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_343 — PASS
- Allocation: ad_82@scope_500=$160.0; unallocated $0.0
- Departs from tool baseline because: The baseline plan prioritized ad_81 based on volume, but the objective is net_value, which favors ad_82 due to its higher contribution per order.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_346 — PASS
- Allocation: ad_93@scope_504=$125.0; unallocated $0.0
- Departs from tool baseline because: The baseline plan was overridden to prioritize net value per the question's specific instruction, rather than the greedy outcome-based allocation.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_347 — PASS
- Allocation: ad_155@scope_158=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_348 — PASS
- Allocation: ad_33@scope_506=$150.0; unallocated $0.0
- Departs from tool baseline because: The baseline plan suggested funding ad_34; I have overridden this to fund ad_33 because it has a significantly lower cost per outcome and meets the secondary return rate limit.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_349 — PASS
- Allocation: ad_25@scope_507=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_350 — PASS
- Allocation: ad_81@scope_1249=$160; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_351 — PASS
- Allocation: ad_38@scope_865=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_352 — PASS
- Allocation: ad_28@scope_299=$69.0, ad_29@scope_300=$75.0; unallocated $71.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_353 — PASS
- Allocation: ad_107@scope_867=$70, ad_108@scope_868=$35; unallocated $35.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_354 — PASS
- Allocation: ad_54@scope_1252=$130; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_355 — PASS
- Allocation: ad_187@scope_248=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_358 — PASS
- Allocation: ad_140@scope_509=$130; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_359 — PASS
- Allocation: ad_117@scope_1255=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_360 — PASS
- Allocation: ad_68@scope_511=$145; unallocated $0.0
- Departs from tool baseline because: The baseline plan was empty; the instruction to allocate the next $145 requires funding the only eligible candidate (ad_68) that meets the secondary limit.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_361 — PASS
- Allocation: ad_85@scope_513=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_362 — PASS
- Allocation: ad_37@scope_874=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_364 — PASS
- Allocation: ad_123@scope_1258=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_365 — PASS
- Allocation: ad_127@scope_877=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_366 — PASS
- Allocation: ad_29@scope_517=$72.0; unallocated $73.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_367 — PASS
- Allocation: ad_12@scope_880=$65; unallocated $65.0
- Departs from tool baseline because: The baseline plan was adjusted because the Seattle scope (scope_879) has an ad-limit capacity of $0, rendering it ineligible for funding despite its performance.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_370 — PASS
- Allocation: ad_42@scope_884=$80; unallocated $80.0
- Departs from tool baseline because: Followed baseline_plan but confirmed scope_883 is closed due to ad-limit_309.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_371 — PASS
- Allocation: ad_75@scope_1261=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_372 — PASS
- Allocation: ad_118@scope_886=$150; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_374 — PASS
- Allocation: ad_33@scope_305=$88.0, ad_34@scope_306=$82.0; unallocated $37.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_375 — PASS
- Allocation: ad_113@scope_1415=$82.0, ad_114@scope_1416=$63.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_376 — PASS
- Allocation: ad_205@scope_1263=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_377 — PASS
- Allocation: ad_13@scope_1266=$130; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_378 — PASS
- Allocation: ad_175@scope_215=$135; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_379 — PASS
- Allocation: ad_207@scope_1268=$125; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_380 — PASS
- Allocation: ad_21@scope_521=$135; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_382 — PASS
- Allocation: ad_107@scope_525=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_383 — PASS
- Allocation: ad_85@scope_1417=$70, ad_86@scope_1418=$50; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_384 — PASS
- Allocation: ad_92@scope_1271=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_385 — PASS
- Allocation: ad_98@scope_891=$65.0; unallocated $65.0
- Departs from tool baseline because: ad-limit_315 restricts scope_890 to $0 spend, overriding the baseline's implicit availability.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_386 — PASS
- Allocation: ad_107@scope_1419=$80.0, ad_108@scope_1420=$60.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_387 — PASS
- Allocation: ad_81@scope_892=$160; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_388 — PASS
- Allocation: ad_216@scope_1273=$120; unallocated $0.0
- Departs from tool baseline because: The signed trafficking handoff (ad-limit_915) mandates English copy, which dictates the choice of ad_216 over ad_217.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_389 — PASS
- Allocation: ad_54@scope_527=$130; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_390 — PASS
- Allocation: ad_118@scope_529=$75.0; unallocated $75.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_391 — PASS
- Allocation: ad_220@scope_1275=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_392 — PASS
- Allocation: ad_24@scope_1421=$80.0, ad_25@scope_1422=$60.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_393 — PASS
- Allocation: ad_144@scope_129=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_394 — PASS
- Allocation: ad_193@scope_896=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_395 — PASS
- Allocation: ad_86@scope_530=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_396 — PASS
- Allocation: ad_46@scope_898=$60.0, ad_47@scope_899=$35.0; unallocated $25.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_397 — PASS
- Allocation: ad_208@scope_1277=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_398 — PASS
- Allocation: ad_135@scope_900=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_399 — PASS
- Allocation: ad_123@scope_233=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_400 — PASS
- Allocation: ad_46@scope_902=$60, ad_47@scope_903=$60; unallocated $0.0
- Departs from tool baseline because: The baseline plan was modified to utilize the available capacity in both regions rather than concentrating all spend in one scope, as both are eligible and perform within the secondary limit.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_401 — PASS
- Allocation: ad_46@scope_1423=$70.0, ad_47@scope_1424=$50.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_402 — PASS
- Allocation: ad_67@scope_1425=$52.0, ad_68@scope_1426=$83.0; unallocated $10.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_404 — PASS
- Allocation: ad_67@scope_1427=$67.0, ad_68@scope_1428=$78.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_406 — PASS
- Allocation: ad_114@scope_534=$72.0; unallocated $73.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_407 — PASS
- Allocation: ad_51@scope_1279=$125.0; unallocated $0.0
- Departs from tool baseline because: The question requires using Country Home play-focused creative, favoring ad_51's lower late gift delivery rate.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_408 — PASS
- Allocation: ad_114@scope_536=$145; unallocated $0.0
- Departs from tool baseline because: Ad_113 failed the secondary limit, requiring the selection of the next best eligible ad (ad_114).
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_409 — PASS
- Allocation: ad_213@scope_1281=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_411 — PASS
- Allocation: ad_171@scope_202=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_412 — PASS
- Allocation: ad_146@scope_135=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_413 — PASS
- Allocation: ad_127@scope_1284=$160; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_414 — PASS
- Allocation: ad_92@scope_321=$73.0, ad_93@scope_322=$70.0; unallocated $41.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_415 — PASS
- Allocation: ad_166@scope_185=$145; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_416 — PASS
- Allocation: ad_107@scope_1429=$80.0, ad_108@scope_1430=$60.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_417 — PASS
- Allocation: ad_24@scope_540=$140; unallocated $0.0
- Departs from tool baseline because: The baseline plan was empty; I allocated the full budget to the most efficient ad (ad_24) in the only eligible scope (scope_540).
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_418 — PASS
- Allocation: ad_72@scope_542=$78.16, ad_71@scope_543=$71.84; unallocated $0.0
- Departs from tool baseline because: The baseline plan allocated the entire $150 to ad_72; I have split the budget to maintain the existing Nashik delivery (ad_71) as it is also performing within the secondary limit and has sufficient room.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_419 — PASS
- Allocation: ad_01@scope_906=$60.0, ad_05@scope_907=$35.0; unallocated $25.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_421 — PASS
- Allocation: ad_24@scope_546=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_422 — PASS
- Allocation: ad_01@scope_547=$120; unallocated $0.0
- Departs from tool baseline because: The baseline plan suggested funding ad_05 due to a misinterpretation of spend room; ad_01 is the superior performer and is selected instead.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_423 — PASS
- Allocation: ad_64@scope_909=$70; unallocated $70.0
- Departs from tool baseline because: Scope 908 is excluded due to ad-limit_335 (zero capacity in force).
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_424 — PASS
- Allocation: ad_157@scope_165=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_425 — PASS
- Allocation: ad_97@scope_1287=$130; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_426 — PASS
- Allocation: ad_21@scope_297=$58, ad_23@scope_298=$77; unallocated $46.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_427 — PASS
- Allocation: ad_185@scope_244=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_429 — PASS
- Allocation: none; unallocated $140.0
- Departs from tool baseline because: Both eligible ads failed the secondary limit requirement of 94%.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_430 — PASS
- Allocation: ad_67@scope_913=$72.0, ad_68@scope_914=$35.0; unallocated $38.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_431 — PASS
- Allocation: ad_24@scope_550=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_432 — PASS
- Allocation: ad_23@scope_552=$67.0; unallocated $68.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_433 — WARN
- Allocation: ad_24@scope_253=$110; unallocated $30.0
- Evidence: ok
- Reasoning: ad_24/scope_253: CPO 6.47 vs pooled 5.29 (may be a per-delivery figure)
- Decision: ok

### case_434 — PASS
- Allocation: ad_64@scope_918=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_435 — PASS
- Allocation: ad_220@scope_1289=$160; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_436 — PASS
- Allocation: ad_68@scope_920=$72; unallocated $73.0
- Departs from tool baseline because: Followed baseline for scope 920; scope 919 was excluded due to the $0.00 in-force ad-limit.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_437 — PASS
- Allocation: ad_127@scope_237=$160; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_438 — PASS
- Allocation: ad_163@scope_179=$135; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_440 — PASS
- Allocation: ad_29@scope_556=$138.0; unallocated $7.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_441 — PASS
- Allocation: ad_47@scope_921=$60, ad_47@scope_922=$35; unallocated $25.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_442 — WARN
- Allocation: ad_13@scope_293=$60, ad_12@scope_294=$60; unallocated $0.0
- Departs from tool baseline because: The question provides specific fixed booking options that override the greedy baseline allocation.
- Evidence: no outcome or secondary report cited
- Reasoning: ad_13/scope_293: secondary 15.0 vs recomputed 8.0; ad_12/scope_294: secondary 5.0 vs recomputed 8.33
- Decision: ok

### case_443 — PASS
- Allocation: ad_63@scope_923=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_444 — PASS
- Allocation: ad_85@scope_925=$60.0, ad_86@scope_926=$35.0; unallocated $25.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_446 — PASS
- Allocation: ad_102@scope_323=$51.0, ad_101@scope_324=$71.0; unallocated $54.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_447 — PASS
- Allocation: ad_05@scope_930=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_448 — PASS
- Allocation: ad_97@scope_1292=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_449 — WARN
- Allocation: ad_173@scope_206=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: question asks for a test but none is proposed
- Decision: ok

### case_450 — PASS
- Allocation: ad_128@scope_933=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_451 — PASS
- Allocation: ad_51@scope_1294=$125.0; unallocated $0.0
- Departs from tool baseline because: The baseline plan was updated to select ad_51 over ad_50 because ad_51 demonstrated a superior secondary metric (4.92% late delivery rate vs 5.77%), providing a safer margin against the 8% limit for late-season gift shoppers.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_452 — PASS
- Allocation: ad_72@scope_1297=$150; unallocated $0.0
- Departs from tool baseline because: The question requires the creative to use Parbhani participating parlour wording and storefront creative; ad_72 meets this requirement for the Parbhani scope, whereas ad_71 is for Nashik.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_453 — PASS
- Allocation: ad_98@scope_558=$130; unallocated $0.0
- Departs from tool baseline because: The baseline plan was empty, but the question requires allocating the $130 budget to the only eligible ad that passes the secondary limit.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_454 — PASS
- Allocation: ad_215@scope_1299=$155; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_455 — WARN
- Allocation: ad_217@scope_1301=$120.0; unallocated $0.0
- Departs from tool baseline because: ad-limit_921 requires Telugu copy, making the English baseline ad_216 ineligible for the Hyderabad scope.
- Evidence: ok
- Reasoning: ok
- Decision: scope_1301: ad_216 beats funded ad_217 on cost_per_outcome and also passes the limit (check the question's override)

### case_456 — PASS
- Allocation: ad_195@scope_1303=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_457 — PASS
- Allocation: ad_167@scope_189=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_458 — PASS
- Allocation: ad_159@scope_169=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_459 — PASS
- Allocation: ad_24@scope_1306=$110.0; unallocated $30.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_460 — PASS
- Allocation: ad_123@scope_935=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_461 — PASS
- Allocation: ad_97@scope_560=$130.0; unallocated $0.0
- Departs from tool baseline because: The baseline_plan was empty; funding was allocated to the best-performing eligible ad (ad_97) in the only eligible scope (scope_560) to satisfy the budget request.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_462 — PASS
- Allocation: ad_11@scope_939=$62.0; unallocated $63.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_463 — PASS
- Allocation: ad_92@scope_940=$62, ad_93@scope_941=$35; unallocated $28.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_464 — PASS
- Allocation: ad_11@scope_943=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_465 — PASS
- Allocation: ad_37@scope_1431=$57.0, ad_38@scope_1432=$88.0; unallocated $10.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_466 — PASS
- Allocation: ad_11@scope_562=$125; unallocated $0.0
- Departs from tool baseline because: The baseline_plan was empty; funding ad_11 in scope_562 to utilize the available $125 budget as requested.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_467 — PASS
- Allocation: ad_13@scope_945=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_468 — PASS
- Allocation: ad_123@scope_947=$78, ad_124@scope_948=$77; unallocated $0.0
- Departs from tool baseline because: The baseline plan only allocated to scope_947; we split the budget to include the eligible and high-performing scope_948 (ad_124) up to its specific ad-limit capacity of $77.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_469 — PASS
- Allocation: ad_37@scope_1309=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_470 — PASS
- Allocation: ad_101@scope_564=$135; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_471 — PASS
- Allocation: ad_153@scope_152=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_472 — PASS
- Allocation: ad_51@scope_949=$62.0, ad_51@scope_950=$35.0; unallocated $28.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_473 — PASS
- Allocation: ad_38@scope_952=$77.0; unallocated $78.0
- Departs from tool baseline because: Followed baseline_plan but confirmed ad_37 is ineligible due to ad-limit_371.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_474 — PASS
- Allocation: ad_182@scope_231=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_477 — PASS
- Allocation: ad_12@scope_568=$116.0; unallocated $14.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_479 — PASS
- Allocation: ad_181@scope_227=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_480 — WARN
- Allocation: ad_58@scope_955=$68, ad_61@scope_956=$67; unallocated $0.0
- Departs from tool baseline because: The baseline plan only funded the US Eastern scope; I split the budget to include the US Pacific scope as well.
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ok

### case_481 — PASS
- Allocation: ad_107@scope_572=$140; unallocated $0.0
- Departs from tool baseline because: The baseline plan was empty; I allocated the budget to the most efficient ad in the only eligible scope.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_482 — PASS
- Allocation: ad_101@scope_574=$67.0; unallocated $68.0
- Departs from tool baseline because: The baseline plan allocated $68 to ad_102, but ad_102 has zero qualifying outcomes and thus no cost-per-outcome metric to justify funding; it is excluded to prioritize the performing ad_101.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_483 — PASS
- Allocation: ad_67@scope_1312=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_484 — PASS
- Allocation: ad_63@scope_957=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_485 — PASS
- Allocation: ad_46@scope_1315=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_486 — PASS
- Allocation: ad_165@scope_183=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_487 — PASS
- Allocation: ad_05@scope_576=$60.0; unallocated $60.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_488 — PASS
- Allocation: ad_75@scope_961=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_490 — PASS
- Allocation: ad_75@scope_317=$85, ad_76@scope_318=$78; unallocated $41.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_491 — PASS
- Allocation: ad_132@scope_964=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_492 — PASS
- Allocation: ad_124@scope_967=$77; unallocated $78.0
- Departs from tool baseline because: Followed ad-limit_387 which restricts ad_123 spend to 0, overriding the baseline plan's potential to fund it.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_494 — PASS
- Allocation: ad_09@scope_1318=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_495 — PASS
- Allocation: ad_131@scope_1433=$70.0, ad_132@scope_1434=$50.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_497 — PASS
- Allocation: ad_113@scope_581=$145; unallocated $0.0
- Departs from tool baseline because: The baseline plan was empty; the request explicitly asks to allocate the $145 budget to the best-performing eligible creative.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_498 — PASS
- Allocation: ad_68@scope_583=$72.0; unallocated $73.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_499 — PASS
- Allocation: ad_41@scope_970=$160.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_500 — PASS
- Allocation: ad_139@scope_1435=$75.0, ad_140@scope_1436=$55.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_501 — PASS
- Allocation: ad_164@scope_181=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_502 — PASS
- Allocation: ad_01@scope_1321=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_503 — PASS
- Allocation: ad_186@scope_246=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_505 — PASS
- Allocation: ad_117@scope_975=$75.0, ad_118@scope_976=$35.0; unallocated $40.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_507 — PASS
- Allocation: ad_37@scope_586=$155; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_510 — PASS
- Allocation: ad_132@scope_590=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_512 — PASS
- Allocation: ad_11@scope_980=$62.0, ad_11@scope_981=$35.0; unallocated $28.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_513 — PASS
- Allocation: none; unallocated $135.0
- Departs from tool baseline because: The placement is blocked by inventory guidelines (ad-limit_659) requiring a dual-matcha product card which no currently fundable ad satisfies.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_514 — PASS
- Allocation: ad_93@scope_983=$62.0; unallocated $63.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_515 — PASS
- Allocation: ad_72@scope_1437=$85.0, ad_71@scope_1438=$65.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_516 — PASS
- Allocation: ad_11@scope_1325=$125.0; unallocated $0.0
- Departs from tool baseline because: The baseline plan was updated to select ad_11 over ad_09 due to the requirement for AirPods Max 2 creative and the lower late fulfillment rate.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_517 — PASS
- Allocation: ad_33@scope_1328=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_518 — PASS
- Allocation: ad_128@scope_594=$160.0; unallocated $0.0
- Departs from tool baseline because: The baseline incorrectly ranked by net_value without applying the specific contribution terms and projection logic required by the question.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_519 — PASS
- Allocation: ad_24@scope_984=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_520 — PASS
- Allocation: ad_13@scope_596=$123.0; unallocated $7.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_521 — PASS
- Allocation: ad_75@scope_598=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_522 — PASS
- Allocation: ad_93@scope_600=$62.0; unallocated $63.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_523 — PASS
- Allocation: ad_85@scope_1439=$70, ad_86@scope_1440=$50; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_525 — PASS
- Allocation: ad_108@scope_601=$70.0; unallocated $70.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_526 — PASS
- Allocation: ad_97@scope_990=$65.0, ad_98@scope_991=$35.0; unallocated $30.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_528 — PASS
- Allocation: ad_174@scope_211=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_529 — PASS
- Allocation: ad_93@scope_994=$62.0, ad_93@scope_995=$35.0; unallocated $28.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_531 — PASS
- Allocation: ad_177@scope_219=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_532 — PASS
- Allocation: ad_11@scope_1441=$125; unallocated $0.0
- Departs from tool baseline because: The baseline plan was overridden to prioritize net_value as requested, rather than the greedy outcome-count ranking.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_533 — WARN
- Allocation: ad_41@scope_1442=$60.0, ad_42@scope_1443=$90.0; unallocated $10.0
- Evidence: ok
- Reasoning: question asks for a test but none is proposed
- Decision: ok

### case_534 — PASS
- Allocation: ad_131@scope_1331=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_535 — PASS
- Allocation: ad_63@scope_605=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_536 — PASS
- Allocation: ad_205@scope_1333=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_537 — PASS
- Allocation: ad_55@scope_996=$65.0, ad_55@scope_997=$35.0; unallocated $30.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_538 — PASS
- Allocation: ad_23@scope_999=$135; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_539 — PASS
- Allocation: ad_143@scope_127=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_541 — PASS
- Allocation: ad_139@scope_250=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_542 — PASS
- Allocation: ad_108@scope_606=$140; unallocated $0.0
- Departs from tool baseline because: The baseline plan was empty; I allocated the full budget to the only eligible ad that passed the secondary limit.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_543 — PASS
- Allocation: ad_85@scope_1003=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_544 — PASS
- Allocation: ad_117@scope_1006=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_545 — PASS
- Allocation: ad_98@scope_608=$65.0; unallocated $65.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_546 — PASS
- Allocation: ad_29@scope_1008=$72.0, ad_29@scope_1009=$35.0; unallocated $38.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_547 — PASS
- Allocation: ad_124@scope_1011=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_548 — WARN
- Allocation: ad_113@scope_609=$145; unallocated $0.0
- Departs from tool baseline because: The baseline plan was empty; I allocated the full budget to the most efficient ad in the only eligible scope.
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ok

### case_550 — PASS
- Allocation: ad_145@scope_131=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_551 — PASS
- Allocation: ad_136@scope_613=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_552 — PASS
- Allocation: ad_63@scope_1013=$70, ad_64@scope_1014=$35; unallocated $35.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_553 — PASS
- Allocation: ad_139@scope_615=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_554 — PASS
- Allocation: ad_114@scope_617=$145; unallocated $0.0
- Departs from tool baseline because: The baseline plan was empty; I allocated the full budget to the best-performing ad in the only eligible scope.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_555 — PASS
- Allocation: ad_64@scope_619=$70.0; unallocated $70.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_556 — PASS
- Allocation: ad_28@scope_1015=$72.0, ad_29@scope_1016=$35.0; unallocated $38.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_557 — PASS
- Allocation: ad_51@scope_1018=$62.0; unallocated $63.0
- Departs from tool baseline because: ad-limit_429 restricts ad_50 to $0 spend, overriding the baseline plan's potential to fund it.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_559 — PASS
- Allocation: ad_51@scope_622=$62.0; unallocated $63.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_561 — PASS
- Allocation: ad_67@scope_187=$145; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_562 — PASS
- Allocation: ad_54@scope_623=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_565 — PASS
- Allocation: ad_184@scope_239=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_567 — PASS
- Allocation: ad_37@scope_1025=$78, ad_38@scope_1026=$77; unallocated $0.0
- Departs from tool baseline because: The baseline plan allocated the entire budget to ad_37; I split the budget to utilize the available capacity in both eligible scopes (ad_38 in New York and ad_37 in California) to maximize total outcomes.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_568 — PASS
- Allocation: ad_09@scope_627=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_569 — PASS
- Allocation: ad_51@scope_1444=$125.0; unallocated $0.0
- Departs from tool baseline because: The baseline plan ranked by net_value instead of cost_per_outcome as requested by the prompt's specific contribution terms.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_570 — PASS
- Allocation: ad_12@scope_1335=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_571 — PASS
- Allocation: ad_23@scope_628=$67.0; unallocated $68.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_572 — PASS
- Allocation: ad_132@scope_1337=$120; unallocated $0.0
- Departs from tool baseline because: Ad_132 is selected over the baseline ad_131 because it has a lower confirmed failure rate (6.35% vs 7.84%) while maintaining the same cost per outcome.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_573 — PASS
- Allocation: ad_113@scope_1340=$145; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_574 — PASS
- Allocation: ad_33@scope_1027=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_575 — PASS
- Allocation: ad_34@scope_1029=$75.0, ad_34@scope_1030=$35.0; unallocated $40.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_576 — PASS
- Allocation: ad_61@scope_1032=$67; unallocated $68.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_577 — PASS
- Allocation: ad_51@scope_630=$125; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_578 — PASS
- Allocation: ad_108@scope_632=$70; unallocated $70.0
- Departs from tool baseline because: The baseline plan allocated $70 to ad_107, but I have zeroed this out because ad_107 has zero confirmed outcomes and is not a fundable winner.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_579 — PASS
- Allocation: ad_210@scope_1342=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_580 — PASS
- Allocation: ad_82@scope_634=$160; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_581 — PASS
- Allocation: ad_67@scope_1344=$145; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_582 — PASS
- Allocation: ad_72@scope_1347=$150; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_584 — PASS
- Allocation: ad_42@scope_1033=$80.0, ad_42@scope_1034=$35.0; unallocated $45.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_585 — PASS
- Allocation: ad_118@scope_1035=$75.0, ad_118@scope_1036=$35.0; unallocated $40.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_586 — PASS
- Allocation: ad_75@scope_638=$139.0; unallocated $16.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_587 — PASS
- Allocation: ad_58@scope_1351=$135; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_588 — WARN
- Allocation: ad_218@scope_1353=$125.0; unallocated $0.0
- Departs from tool baseline because: Signed trafficking handoff (ad-limit_933) mandates the black SKU (ad_218) for the current California placement.
- Evidence: ok
- Reasoning: ok
- Decision: scope_1353: ad_219 beats funded ad_218 on cost_per_outcome and also passes the limit (check the question's override)

### case_589 — PASS
- Allocation: ad_50@scope_1037=$63.0, ad_51@scope_1038=$62.0; unallocated $0.0
- Departs from tool baseline because: The baseline plan was modified to respect the specific ad-limit capacity of $62 for ad_51 in scope_1038.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_590 — PASS
- Allocation: ad_131@scope_640=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_591 — PASS
- Allocation: ad_124@scope_1039=$77.0, ad_124@scope_1040=$35.0; unallocated $43.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_592 — PASS
- Allocation: ad_75@scope_315=$69.0, ad_76@scope_316=$78.0; unallocated $57.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_593 — PASS
- Allocation: ad_139@scope_1041=$130; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_595 — PASS
- Allocation: ad_71@scope_1355=$150; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_596 — PASS
- Allocation: ad_41@scope_162=$160; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_597 — PASS
- Allocation: ad_11@scope_642=$62.0; unallocated $63.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_598 — PASS
- Allocation: ad_33@scope_303=$60, ad_34@scope_304=$82; unallocated $65.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_599 — PASS
- Allocation: ad_61@scope_1358=$135; unallocated $0.0
- Departs from tool baseline because: The baseline was modified to select ad_61 over ad_58 due to the superior secondary metric (failure rate), despite the requirement to remove the checklist from the creative.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_600 — PASS
- Allocation: ad_63@scope_1445=$50.0, ad_64@scope_1446=$80.0; unallocated $10.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_601 — PASS
- Allocation: ad_13@scope_1361=$130; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_602 — PASS
- Allocation: ad_131@scope_1047=$120; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_603 — PASS
- Allocation: ad_67@scope_1050=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_604 — PASS
- Allocation: ad_71@scope_644=$150.0; unallocated $0.0
- Departs from tool baseline because: The baseline plan prioritized the Parbhani scope (ad_72) based on a greedy ranking, but ad_71 in Nashik is more cost-effective per verified outcome and is therefore the better choice for the $150 budget.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_605 — PASS
- Allocation: ad_68@scope_1053=$72.0, ad_68@scope_1054=$35.0; unallocated $38.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_606 — PASS
- Allocation: ad_50@scope_1364=$125; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_607 — PASS
- Allocation: ad_37@scope_1367=$155; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_608 — PASS
- Allocation: ad_29@scope_1056=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_609 — PASS
- Allocation: ad_140@scope_646=$65.0; unallocated $65.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_610 — PASS
- Allocation: ad_124@scope_1369=$155.0; unallocated $0.0
- Departs from tool baseline because: Ad_124 is selected over ad_123 because it demonstrates a lower return rate (4.84% vs 5.0%) while maintaining identical net value performance.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_611 — PASS
- Allocation: ad_135@scope_1058=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_612 — PASS
- Allocation: ad_197@scope_1371=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_613 — PASS
- Allocation: ad_180@scope_225=$145.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_614 — PASS
- Allocation: ad_23@scope_1373=$135.0; unallocated $0.0
- Departs from tool baseline because: ad_23 has a higher spend capacity ($135 vs $116) and a lower rejected claim rate (4.55% vs 5.0%) than ad_21, making it the superior choice for the full budget.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_617 — PASS
- Allocation: ad_92@scope_1066=$125.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_618 — PASS
- Allocation: ad_41@scope_1447=$75.0, ad_42@scope_1448=$85.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_619 — PASS
- Allocation: ad_82@scope_647=$80.0; unallocated $80.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_620 — PASS
- Allocation: ad_64@scope_1068=$70.0, ad_64@scope_1069=$35.0; unallocated $35.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_621 — PASS
- Allocation: ad_85@scope_648=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_622 — WARN
- Allocation: ad_97@scope_1070=$65, ad_98@scope_1071=$65; unallocated $0.0
- Departs from tool baseline because: The baseline plan only funded the Colorado scope; I split the budget to include the Texas scope because it has confirmed performance and available capacity within the $130 total budget.
- Evidence: no outcome or secondary report cited
- Reasoning: ok
- Decision: ok

### case_624 — PASS
- Allocation: ad_117@scope_1074=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_625 — PASS
- Allocation: ad_76@scope_1375=$128.0; unallocated $27.0
- Departs from tool baseline because: Ad 76 is chosen over ad 75 due to the specific trim-identification requirement in the signed conditions (ad-limit_692) and the $128 spend cap.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_626 — PASS
- Allocation: ad_81@scope_649=$160; unallocated $0.0
- Departs from tool baseline because: The baseline plan was updated to prioritize net value per the request's specific contribution terms and reservation price calculation.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_627 — PASS
- Allocation: ad_203@scope_1377=$130; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_628 — PASS
- Allocation: ad_81@scope_1449=$60.0, ad_82@scope_1450=$90.0; unallocated $10.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_629 — PASS
- Allocation: ad_76@scope_1078=$77.0; unallocated $78.0
- Departs from tool baseline because: ad-limit_484 restricts scope_1077 to 0 capacity.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_631 — WARN
- Allocation: ad_97@scope_1451=$55, ad_98@scope_1452=$75; unallocated $0.0
- Departs from tool baseline because: Adjusted allocations to maximize budget utilization across both eligible markets while respecting the $75 cap on ad_98 and the secondary limit failure of ad_99.
- Evidence: ok
- Reasoning: question asks for a test but none is proposed
- Decision: ok

### case_632 — PASS
- Allocation: ad_168@scope_194=$155.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_634 — PASS
- Allocation: ad_37@scope_653=$155; unallocated $0.0
- Departs from tool baseline because: The baseline plan incorrectly prioritized ad_38 due to a rigid adherence to its cap, whereas ad_37 is more efficient and has no spend limit in this scope.
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_635 — PASS
- Allocation: ad_139@scope_654=$130.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_638 — PASS
- Allocation: ad_188@scope_1453=$150; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_639 — PASS
- Allocation: ad_188@scope_1455=$150.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_640 — PASS
- Allocation: ad_189@scope_1458=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_641 — PASS
- Allocation: ad_190@scope_1460=$120.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_642 — PASS
- Allocation: ad_107@scope_1462=$140; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok

### case_643 — PASS
- Allocation: ad_107@scope_1464=$140.0; unallocated $0.0
- Evidence: ok
- Reasoning: ok
- Decision: ok
