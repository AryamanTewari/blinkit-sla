# Grounding pack
All records are synthetic, not actual Blinkit performance. SLA means delivery_min <= 10. Four-week sample.

## Grounding data

Source: outputs/part_a_results.txt

```text
raw_rows = 9060
duplicate_rows = 60
rows_after_dedupe = 9000
blank_delivery_min = 266
impossible_delivery = 23
impossible_distance = 42
distinct_cluster_spellings_before = 17
distinct_category_spellings_before = 10
distinct_cluster_after = 6
distinct_category_after = 5
median_valid_delivery = 9.0000
median_valid_distance = 1.8000
rows_clean = 8734
distinct_order_dates = 28
orders_mumbai = 4349
orders_bengaluru = 4385
on_time_pct = 77.9025
on_time_pct_strict = 65.0905
mean_delivery_min = 8.7362
median_delivery_min = 9.0000
fruits_veg_orders = 1891
evening_peak_orders = 2757
```

Source: outputs/part_b_results.txt

```text
cells_with_150_or_more = 24
bottleneck_1 = Andheri | Evening
bottleneck_1_on_time_pct = 8.2627
bottleneck_2 = Koramangala | Evening
bottleneck_2_on_time_pct = 30.5785
bottleneck_3 = Whitefield | Lunch
bottleneck_3_on_time_pct = 51.4986
fourth_lowest_cell = Powai | Evening
fourth_lowest_on_time_pct = 70.1717
lowest_band = Evening
lowest_band_on_time_pct = 54.2256
lowest_category = Fruits & Vegetables
lowest_category_on_time_pct = 62.8239
lowest_cluster = Andheri
lowest_cluster_on_time_pct = 64.9351
bottleneck_orders = 1323
test1_mean_a = 8.1374
test1_mean_b = 12.0907
test1_t = -52.8482
test1_df = 1676.2445
test1_p_one_tail = 0.0000
test1_reject_h0 = yes
test2_mean_a = 8.2602
test2_mean_b = 8.3104
test2_t = -0.6139
test2_df = 2882.7790
test2_p_one_tail = 0.2697
test2_reject_h0 = no
```

Source: outputs/part_c_results.txt

```text
corr_riders_evening_peak = -0.9607
corr_items_distance = -0.0158
full_model_r2 = 0.6792
full_model_coef_evening_peak = 2.7852
full_model_coef_riders = 0.2662
model_n = 8734
model_r2 = 0.6790
coef_intercept = 2.4396
p_intercept = 0.0000
coef_items = 0.3472
p_items = 0.0000
coef_distance_km = 2.0674
p_distance_km = 0.0000
coef_evening_peak = 2.5454
p_evening_peak = 0.0000
coef_fruits_veg = 1.5656
p_fruits_veg = 0.0000
fix_rank_1 = shorter_radius_0_5km
fix_rank_1_minutes_saved = 9028.5037
fix_rank_2 = evening_peak_capacity
fix_rank_2_minutes_saved = 7017.7456
fix_rank_3 = fruits_veg_picking
fix_rank_3_minutes_saved = 2960.5123
clusters_flagged_residual_gt_0_5 = Andheri
top_residual_cluster = Andheri
top_residual_cluster_mean = 0.9345
```

Andheri is in Mumbai; Koramangala and Whitefield are in Bengaluru (generate_data.py).

## Decision guidelines
- Use inclusive SLA as the North Star and strict SLA as a guardrail; compare cells with at least 150 orders.
- Use alpha 0.05; Test 1 is exploratory because the worst cells were selected on the same data. Test 2 non-rejection does not prove equality. A displayed p-value of 0.0000 is rounded, not exactly zero.
- Rank estimated savings by the final model, but prioritise evening capacity first because it targets the two worst cells; radius second and picking third (docs/part_c_findings.md).
- Flag mean residuals above +0.5 minutes; investigate omitted local factors rather than claiming a cause.
- Pilot the first fix with randomised comparable evening store-shifts, control existing capacity, treatment added capacity, primary mean delivery minutes, H0 treatment >= control, H1 treatment < control, alpha 0.05. Savings are neither guaranteed nor necessarily additive.

## Guardrails
Use aggregate synthetic data only, never PII. Do not invent unsupported facts. Require human verification and approval before action.
