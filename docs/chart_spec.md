# Chart specifications

## 1. Cluster SLA comparison
Question: which clusters have the weakest SLA? Horizontal bar chart for categorical comparison. X: on-time rate (%), 0–100; Y: cluster. Zero baseline preserves proportional bar lengths and avoids a lie factor above 1. Use colour-blind-friendly blue bars and orange for the weakest cluster, with labels.
Source: outputs/part_b_cluster_table.csv.

| cluster | orders | on_time_pct | mean_delivery_min |
| --- | --- | --- | --- |
| Andheri | 1463 | 64.9351 | 9.6446 |
| Koramangala | 1482 | 71.8623 | 9.0607 |
| Whitefield | 1447 | 76.5722 | 8.8487 |
| Powai | 1437 | 84.2032 | 8.3104 |
| HSR Layout | 1456 | 85.0275 | 8.2754 |
| Thane | 1449 | 85.0932 | 8.2602 |

## 2. Cluster and time-band bottlenecks
Question: when does each cluster fail? Heatmap for comparison across two categorical dimensions. X: band (Morning, Lunch, Afternoon, Evening); Y: cluster; cell value: on-time rate (%). No bar baseline; fix the colour scale at 0–100 to avoid exaggeration. Use a colour-blind-friendly sequential blue saturation scale and numeric labels.
Source: outputs/part_b_cell_table.csv.

| cell | orders | on_time_pct | mean_delivery_min |
| --- | --- | --- | --- |
| Andheri \| Evening | 472 | 8.2627 | 13.6377 |
| Koramangala \| Evening | 484 | 30.5785 | 11.8079 |
| Whitefield \| Lunch | 367 | 51.4986 | 10.4741 |
| Powai \| Evening | 466 | 70.1717 | 9.4871 |
| HSR Layout \| Evening | 458 | 72.0524 | 9.3166 |
| Thane \| Evening | 452 | 73.0088 | 9.2854 |
| Whitefield \| Evening | 425 | 75.5294 | 9.1506 |
| HSR Layout \| Morning | 306 | 89.5425 | 7.7614 |
| Thane \| Morning | 338 | 89.9408 | 7.7751 |
| Thane \| Lunch | 379 | 90.2375 | 7.8971 |
| Powai \| Afternoon | 278 | 90.2878 | 7.7266 |
| Powai \| Lunch | 378 | 90.4762 | 7.7169 |
| Koramangala \| Lunch | 397 | 90.9320 | 7.8942 |
| Whitefield \| Afternoon | 314 | 91.0828 | 7.7006 |
| HSR Layout \| Lunch | 374 | 91.4439 | 7.8824 |
| Whitefield \| Morning | 341 | 91.4956 | 7.7801 |
| Thane \| Afternoon | 280 | 91.7857 | 7.6821 |
| Andheri \| Afternoon | 317 | 91.7981 | 7.6877 |
| HSR Layout \| Afternoon | 318 | 91.8239 | 7.7327 |
| Andheri \| Morning | 297 | 91.9192 | 7.7576 |
| Andheri \| Lunch | 377 | 92.0424 | 7.7772 |
| Powai \| Morning | 315 | 92.0635 | 7.7968 |
| Koramangala \| Morning | 317 | 92.4290 | 7.6120 |
| Koramangala \| Afternoon | 284 | 92.6056 | 7.6268 |

## 3. Estimated fix savings
Question: which scenario saves the most minutes? Horizontal bar chart for comparison. X: estimated minutes saved over four weeks; Y: fix. Zero baseline prevents exaggeration of differences. Use a single blue hue and orange highlight for the recommended first pilot, with labels.
Source: outputs/part_c_results.txt.

| Fix | Estimated minutes saved |
|---|---:|
| shorter_radius_0_5km | 9028.5037 |
| evening_peak_capacity | 7017.7456 |
| fruits_veg_picking | 2960.5123 |

## Dashboard
Use a tiled layout with cluster bars and heatmap side by side and fix savings below. Selecting a cluster filters the heatmap; a band selector filters the heatmap as well. Keep the fix chart explicitly labelled as an unfiltered regional scenario because the supplied estimates are not cluster-specific. Show the inclusive SLA definition and sample period throughout.
