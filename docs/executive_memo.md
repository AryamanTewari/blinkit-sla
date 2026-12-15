# Memo to the regional operations director

**Problem.** The synthetic four-week sample shows an inclusive on-time delivery rate of 77.9025%. The regional average conceals Andheri Evening at 8.2627%, Koramangala Evening at 30.5785% and Whitefield Lunch at 51.4986%. We need to choose three operational fixes rather than treat every store alike.

**Challenge.** Cleaning removed 60 duplicates and 266 orders with missing delivery times. Missing outcomes may bias the SLA estimate. The bottleneck comparison rejects its null hypothesis, but the cells were selected because they looked worst, overstating the evidence. Andheri's mean residual of +0.9345 minutes suggests omitted local factors; cause unknown.

**Resolution.** Pilot evening capacity first (7017.7456 estimated minutes saved) because it targets the two worst cells. Assess a 0.5 km radius reduction second (9028.5037 minutes), subject to customer coverage, and improve fruits and vegetables picking third (2960.5123 minutes). These estimates are model scenarios, not guaranteed or additive savings. The key caveat is that adding riders may not eliminate the peak penalty if local queues are responsible. The regional operations lead should prepare a randomised evening store-shift pilot by 22 December 2026 (proposed date), comparing mean delivery minutes against existing capacity and monitoring SLA and coverage before expansion.

Sources: outputs/part_a_results.txt, outputs/part_b_results.txt, outputs/part_c_results.txt, docs/part_c_findings.md.
