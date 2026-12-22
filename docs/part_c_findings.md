# Part C — Cuisine Investment Recommendations

## 1. Objective

Part C ranks the 12 cuisines in the cleaned Tier-1 dataset to identify the three cuisines that deserve greater catalog investment. The base score combines average monthly orders, average rating, and restaurant count.

## 2. Recommended cuisines

The base model recommends:

| Rank | Cuisine | Mean orders | Mean rating | Restaurants | Score |
|---:|---|---:|---:|---:|---:|
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

Biryani is the strongest recommendation. It has the highest average monthly orders among the 12 cuisines and the highest investment score.

South Indian ranks second, combining relatively high average orders with a strong average rating.

Mughlai ranks third. Its relatively high average rating and lower restaurant count contribute positively to its score.

## 3. Sensitivity analysis

The model was tested using three alternative weighting scenarios:

| Scenario | Top three cuisines |
|---|---|
| Demand | Biryani, North Indian, South Indian |
| Quality | Desserts, Bakery, Biryani |
| Headroom | Biryani, Mughlai, Bakery |

Only **Biryani** appears in the top three under the base model and all three alternative scenarios.

Therefore, one cuisine is stable across all four rankings. South Indian and Mughlai are recommended by the base model but are not consistently selected across alternative priorities.

## 4. Strength of the third recommendation

Mughlai has a base score of 0.2326, while the fourth-ranked cuisine, Desserts, scores 0.2063.

The difference is approximately 0.0263. This relatively narrow gap indicates that the third recommendation is less decisive than the first two.

## 5. Limitations, Interpretation and Investment actions

The investment score is a prioritisation framework, not a causal model. A higher score does not prove that increasing catalog investment will increase orders.

The analysis uses one monthly snapshot of synthetic restaurant data. It does not establish whether the observed demand is seasonal or sustained over time.

The recommendations should be interpreted conditionally:

- **Biryani:** Proceed as the strongest initial priority because it ranks in the top three under all four scoring scenarios. Validate city-level supply gaps and restaurant acquisition feasibility before expanding.
- **South Indian:** Treat as a demand-led priority. It appears in the base and demand-weighted top three, so further investment is most defensible when the organisation prioritises order demand.
- **Mughlai:** Treat as a provisional headroom-led priority. It appears in the base and headroom-weighted top three, but its narrow lead over Desserts makes the third position less decisive. Compare both cuisines using current supply availability and commercial feasibility before committing resources.

Further validation should use customer demand trends, city-level performance, restaurant availability, and commercial feasibility.

## 6. Conclusion

Biryani is the strongest and most stable investment recommendation. South Indian ranks second and Mughlai third under the base scoring model, but neither is consistently selected across alternative weighting scenarios.

The category team should prioritise validating Biryani opportunities, evaluate South Indian under a demand-led strategy, and compare Mughlai with Desserts before confirming the third investment priority. Final investment decisions should depend on current operational and commercial evidence, not the synthetic dataset alone.