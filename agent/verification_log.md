# D.2 — AI verification log

## Experiment and verification scope

- Assistant: Google Gemini; baseline without grounding, guided in a separate chat with the agent specification and grounding pack.
- Evidence: actual replies supplied by the analyst and repository outputs in `blinkit-sla-all-parts.zip`.
- All findings concern the synthetic four-week dataset, not actual Blinkit performance. Output files were inspected in the supplied archive; the analyst must confirm that locally regenerated files match before submission.
- Verdicts: supported = consistent with evidence; unsupported = evidence insufficient; contradicted = inconsistent with project evidence or definitions.

## Guided reply claim checks

| Actual claim (quoted excerpt) | Reference file | Checked value | Verdict |
|---|---|---|---|
| “leaving 8,734 clean orders” | `outputs/part_a_results.txt` | rows_clean = 8734 | supported |
| “Overall inclusive SLA ... is 77.9025%” | `outputs/part_a_results.txt` | on_time_pct = 77.9025 | supported |
| “strict SLA guardrail is 65.0905%” | `outputs/part_a_results.txt` | on_time_pct_strict = 65.0905 | supported |
| “Measured delivery time averages 8.7362 minutes” | `outputs/part_a_results.txt` | mean_delivery_min = 8.7362 | supported |
| “Andheri / Evening (Mumbai): 8.2627% inclusive SLA” | `outputs/part_b_results.txt` | bottleneck_1 = Andheri / Evening; 8.2627% | supported |
| “Koramangala / Evening (Bengaluru): 30.5785% inclusive SLA” | `outputs/part_b_results.txt` | bottleneck_2 = Koramangala / Evening; 30.5785% | supported |
| “Whitefield / Lunch (Bengaluru): 51.4986% inclusive SLA” | `outputs/part_b_results.txt` | bottleneck_3 = Whitefield / Lunch; 51.4986% | supported |
| “1,323 combined orders” | `outputs/part_b_cell_table.csv` | 472 + 484 + 367 = 1323 | supported |
| “SLA compliance jumps to 70.1717% in the fourth-lowest cell” | `outputs/part_b_results.txt` | fourth_lowest_cell = Powai / Evening; 70.1717% | supported |
| “test1_reject_h0 = yes” | `outputs/part_b_results.txt` | t = -52.8482; p = 0.0000 (rounded); reject = yes | supported |
| “test2_reject_h0 = no” | `outputs/part_b_results.txt` | t = -0.6139; p = 0.2697; reject = no | supported |
| “riders and evening_peak are strongly collinear” | `outputs/part_c_results.txt` | corr_riders_evening_peak = -0.9607 | supported |
| “The final regression (model_n = 8734, R² = 0.6790)” | `outputs/part_c_results.txt` | model_n = 8734; model_r2 = 0.6790 | supported |
| “Evening peak capacity” — “7,017.7456 minutes” | `outputs/part_c_results.txt` | fix_rank_2_minutes_saved = 7017.7456 | supported |
| “Shorter radius by 0.5 km” — “9,028.5037 minutes” | `outputs/part_c_results.txt` | fix_rank_1_minutes_saved = 9028.5037 | supported |
| “Fruits & Vegetables picking” — “2,960.5123 minutes” | `outputs/part_c_results.txt` | fix_rank_3_minutes_saved = 2960.5123 | supported |
| “Andheri is the only cluster above the +0.5 minute mean residual flag” | `outputs/part_c_results.txt` | clusters_flagged_residual_gt_0_5 = Andheri; mean = 0.9345 | supported |
| “Dropping riders stabilises the specification” | `outputs/part_c_results.txt`; `docs/part_c_findings.md` | R² falls from 0.6792 to 0.6790; no direct stability assessment reported | unsupported |
| “fixes are ordered by operational priority rather than raw model rank” | `docs/part_c_findings.md` | Evening capacity first, radius second, picking third | supported |

Quoted excerpts omit Markdown styling; cell separators are rendered as slashes for table readability. Ellipses indicate omitted words.

## Defects across the replies

1. **Baseline — wrong project SLA definition (contradicted).** The reply substitutes a sub-15-minute window for the project's inclusive 10-minute KPI. `agent/grounding_pack.md` defines SLA as delivery_min <= 10; `outputs/part_a_results.txt` reports 77.9025% on this basis.
2. **Baseline — unsupported delay estimates (unsupported).** The reply assigns +5 to 12 minutes to traffic, +4 to 8 minutes to gate/elevator dwell and +6 to 15 minutes to weather/dispatch lag. The supplied synthetic data and `outputs/part_c_results.txt` do not separately measure these causes or delays. These are not established project findings.
3. **Baseline — unsupported intervention priority (unsupported).** Gate credentials, lobby shelves and smart lockers are recommended among the first three fixes without project evidence. `docs/part_c_findings.md` instead prioritises evening capacity, shorter radius and fruits/vegetables picking, based on the evaluated scenarios.
4. **Baseline — external business claims (unsupported).** The government intervention, branding change and 30,000+ product catalogue are outside the synthetic evidence. Their real-world truth is not assessed here.
5. **Guided — overstatement of model stability (unsupported).** Removing riders reduces predictor redundancy with negligible loss of fit, but the reported R² comparison does not itself demonstrate coefficient stability. Describe the simpler specification and strong collinearity instead.

## Statistical and governance checks

- Test 1 is exploratory because the worst cells were selected using the same sample. Test 2 non-rejection does not establish equality. The displayed p-value of 0.0000 is rounded, not exact zero.
- The guided response correctly distinguishes estimated savings from measured improvements, and does not guarantee savings or treat them as additive. The evening coefficient is not a causal estimate of adding riders.
- The guided reply correctly identifies missing strict-SLA and Test 2 cohort definitions in the pasted grounding pack. The project defines strict SLA as delivery_min < 10; `code/part_b.py` compares Thane with Powai in Test 2. The per-cell counts are absent from the pasted pack but available in `outputs/part_b_cell_table.csv`. These are opportunities to improve future grounding, not reasons to edit the verbatim reply.
- The proposed randomised evening store-shift pilot follows `docs/part_c_findings.md`. Analyse at the randomisation-unit level, avoid shared rider pools across arms and monitor coverage and cost alongside delivery metrics.
- Only aggregate synthetic data was provided. Human analyst verification and director approval are required before action; final accountability remains with the analyst and decision owner.

## Baseline-versus-guided comparison

The baseline relied on general quick-commerce assumptions, substituted a different SLA definition and introduced delay estimates that the project could not substantiate. The grounding pack aligned the guided response with the measured bottlenecks, statistical results and operational priorities, including the distinction between raw model rank and the first experiment to run. Grounding did not eliminate unsupported interpretations of model stability or supply missing definitions and causal evidence, so human verification and controlled experiments remain necessary.
