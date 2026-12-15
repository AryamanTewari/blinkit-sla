# Part B findings
Source: outputs/part_b_results.txt, outputs/part_a_results.txt and Part B CSV tables.

(a) Andheri Evening (8.2627%), Koramangala Evening (30.5785%) and Whitefield Lunch (51.4986%) are the worst cells. Powai Evening is fourth at 70.1717%, respectively 70.1717 − 8.2627, 70.1717 − 30.5785 and 70.1717 − 51.4986 percentage points higher.

(b) Evening (54.2256%), Fruits & Vegetables (62.8239%) and Andheri (64.9351%) are the lowest band, category and cluster. Cluster averages combine different hours and conceal the Whitefield lunch and Andheri evening problems.

(c) Inclusive SLA is 77.9025%, versus strict SLA of 65.0905%. Exactly 10 minutes counts only under <= 10, so the boundary must be documented.

(d) Test 1: H0 mean(other orders) >= mean(bottleneck orders); H1 mean(other orders) < mean(bottleneck orders). At alpha 0.05, p = 0.0000 (rounded), reject H0. A Type I error would incorrectly conclude other orders are faster. Selecting the worst cells from the same sample overstates the evidence; validate on fresh data.

(e) Test 2: H0 mean(Thane) >= mean(Powai); H1 mean(Thane) < mean(Powai). At alpha 0.05, p = 0.2697, fail to reject H0. This is not proof of equality. A Type II error would miss a genuine Thane speed advantage.

(f) Cells identify where delays occur, not their cause; unmeasured store queue length could be a lurking variable.
