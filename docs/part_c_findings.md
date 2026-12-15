# Part C findings
Sources: outputs/part_c_results.txt, outputs/part_b_results.txt and outputs/part_c_regression.csv.

## Recommendation
1. Evening peak capacity: estimated 7017.7456 minutes saved. Prioritise Andheri Evening (8.2627% SLA) and Koramangala Evening (30.5785%) because these are the worst cells. This moves the second-ranked fix ahead of the first to target acute service failures.
2. Shorter delivery radius by 0.5 km: estimated 9028.5037 minutes saved, the largest model estimate. This addresses travel time across all cells, including Whitefield Lunch, but coverage and feasibility must be checked.
3. Fruits and vegetables picking: estimated 2960.5123 minutes saved, targeting the lowest category (62.8239% SLA).

The full model R² is 0.6792 versus 0.6790 for the final model. Riders and evening peak correlate at -0.9607; the positive riders coefficient of 0.2662 is counterintuitive and may reflect multicollinearity and demand confounding. Removing the demand-linked ratio sacrifices little fit and simplifies interpretation.

Andheri is flagged with a mean residual of +0.9345 minutes: actual deliveries are slower than predicted on average. Cluster-specific queues or other omitted factors may explain this; cause unknown.

## Experiment
Randomise comparable evening store-shifts within clusters to existing capacity (control) or added rider capacity (test), avoiding shared rider pools across groups. Use mean delivery minutes as the primary metric and inclusive SLA as a secondary metric. H0: mean(test) >= mean(control); H1: mean(test) < mean(control); alpha = 0.05. Analyse at the randomisation-unit level. Monitor service coverage and cost. Regression associations do not establish that adding riders will remove the entire peak penalty; estimated savings are scenarios, not guaranteed or additive benefits.
