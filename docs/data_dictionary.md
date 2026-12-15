# Data dictionary
Defect counts from outputs/part_a_results.txt.

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| orders_raw | order_id | Order identifier | Integer | Order platform | 60 exact duplicate rows inflate volume |
| orders_raw | store_id | Serving dark store | Integer | Store operations | Incorrect store attribution distorts cluster diagnosis |
| orders_raw | cluster | Store cluster | 6 canonical clusters | Regional operations | 17 raw spellings for 6 clusters |
| orders_raw | city | Store city | Mumbai or Bengaluru | Regional operations | Wrong city assignment biases comparisons |
| orders_raw | category | Order category | 5 canonical categories | Catalogue | 10 raw spellings for 5 categories |
| orders_raw | order_ts | Order timestamp | YYYY-MM-DD HH:MM:SS | Order platform | Incorrect clock shifts peak classification |
| orders_raw | items | Basket size | Item count | Picking operations | Count ignores differences in picking complexity |
| orders_raw | distance_km | Store to customer distance | km | Routing | 42 impossible distances above 10 km |
| orders_raw | riders_per_open_order | Online riders per open order | Ratio | Dispatch | Ratio changes with demand and is not independent of peak |
| orders_raw | delivery_min | Order to delivery duration | Minutes | Delivery operations | 266 blanks and 23 impossible values above 90 minutes |
