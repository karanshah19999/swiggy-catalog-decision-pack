# Data Dictionary

The raw dataset contains nine columns. The table below describes each column, its meaning, expected values, owning team, and the data-quality risks identified in this analysis.

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw.csv | restaurant_id | Unique identifier assigned to a restaurant record. | Integer identifier | Data Engineering | Exact duplicate records can inflate restaurant counts. Part A identified and removed 45 exact duplicate rows. |
| restaurants_raw.csv | restaurant_name | Name assigned to the restaurant. | Text | Catalog Operations | Restaurant names are not guaranteed to be unique identifiers. Different restaurants may share similar names, while the same restaurant may appear under different spellings or formats. Because the synthetic dataset does not provide verified real-world identity matching, restaurant names cannot reliably establish whether records represent the same business. Incorrect matching could distort listing counts and chain analysis. |
| restaurants_raw.csv | city | City in which the restaurant is listed. | City name | Catalog Operations | 24 distinct raw city spellings were identified before standardisation and consolidated into 12 canonical city names. Inconsistent spelling can split city-level counts and comparisons. |
| restaurants_raw.csv | cuisine | Cuisine category assigned to the restaurant. | Cuisine category | Catalog Operations | 21 distinct raw cuisine spellings were identified before standardisation and consolidated into 12 canonical cuisine categories. Inconsistent spelling can split cuisine-level counts and comparisons. |
| restaurants_raw.csv | price_for_two | Listed estimated cost for two people. | INR (Indian Rupees); valid values up to INR 3,000 | Pricing Strategy | 13 values exceeded INR 3,000 and were treated as impossible values, then replaced using the median of valid prices. Incorrect prices can lead to inaccurate price-tier classification. |
| restaurants_raw.csv | rating | Customer rating assigned to the restaurant. | Numeric score from 0 to 5 | Quality Management | 109 ratings were blank and 14 ratings exceeded the maximum score of 5. Blank ratings were filled using the observed mean after impossible ratings were replaced using the valid-rating median. |
| restaurants_raw.csv | rating_count | Number of customer ratings received by the restaurant. | Non-negative count | Data Analytics | The number of customer ratings indicates how much review evidence supports each average rating. A restaurant with very few ratings may have a less stable average than one with many ratings. Treating both averages equally can make cuisine-level quality comparisons sensitive to restaurants with limited review counts. This analysis does not use rating_count to weight average ratings, so this limitation should be considered when interpreting quality rankings. |
| restaurants_raw.csv | monthly_orders | Number of orders received by the restaurant in a month. | Non-negative orders per month | Business Analytics | 13 negative monthly-order values were identified and treated as impossible, then replaced using the median of valid order counts. Incorrect values can distort demand comparisons. |
| restaurants_raw.csv | is_chain | Indicates whether the restaurant belongs to a chain. | Yes / No; standardised to 1 / 0 | Catalog Operations | 89 de-duplicated rows contained values other than exactly `Yes` or `No` before standardisation. Values such as `yes`, `Y`, `N`, and `no` require normalisation to avoid incorrect chain classification. |

## Data-quality treatment summary

Part A applies the following cleaning rules:

1. Remove exact duplicate rows, keeping the first occurrence.
2. Count data-quality defects after de-duplication and before replacing invalid values.
3. Standardise city and cuisine spellings into canonical categories.
4. Convert `is_chain` into a binary variable, with `Yes` and `Y` mapped to 1 and other values mapped to 0.
5. Replace impossible ratings, prices, and monthly-order values using the median of valid values calculated across the de-duplicated dataset.
6. Fill blank ratings using the mean of observed ratings after impossible ratings have been replaced.
7. Restrict the analysis to the eight Tier 1 cities and derive price tiers from `price_for_two`.