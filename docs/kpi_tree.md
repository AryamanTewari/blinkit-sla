# KPI tree
All values from outputs/part_a_results.txt.

| Level | Metric and formula | Current value | Owner | Interpretation |
|---|---|---|---|---|
| North Star | mean(on_time) × 100 | 77.9025% | Regional operations | Inclusive 10-minute SLA |
| Driver | mean_delivery_min | 8.7362 min | Fulfilment operations | Faster fulfilment generally improves SLA attainment. |
| Driver | evening_peak_orders / rows_clean × 100 | 2757 / 8734 × 100% | Capacity planning | Higher peak exposure can strain capacity. |
| Driver | fruits_veg_orders / rows_clean × 100 | 1891 / 8734 × 100% | Picking operations | Category mix can increase picking workload. |
| Driver | rows_clean / distinct_order_dates | 8734 / 28 orders/day | Demand planning | Volume increases can strain resources. |
| Guardrail | on_time_pct_strict | 65.0905% | Service quality | Optimising only the inclusive boundary could concentrate orders at exactly 10 minutes. |
| Guardrail | median_delivery_min | 9.0000 min | Store operations | Focusing only on near-threshold orders could worsen typical delivery time. |
| Guardrail | blank_delivery_min / rows_after_dedupe | 266 / 9000 | Data quality | Omitting slow orders could artificially improve the SLA. |

The tree is descriptive; Part C adds predictive associations and prescriptive candidate fixes, not proven causal effects.
