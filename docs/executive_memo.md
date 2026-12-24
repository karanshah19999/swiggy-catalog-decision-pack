# Executive Memo — Swiggy Cuisine Catalog Investment

**To:** Swiggy Category Lead  
**Subject:** Recommended cuisines for further catalog investment  
**Date:** 18 December 2026

### Problem

Swiggy's category team needs to decide which three cuisines deserve greater catalog investment. The decision should prioritise demonstrated demand rather than assumptions about popularity.

### Challenge

The analysis uses a synthetic, single-month dataset, not actual Swiggy operating data. Data quality also required attention: 45 exact duplicate records were removed from 1,665 raw rows, and 109 missing ratings were handled during cleaning. The one-tailed Welch test provides evidence that Premium-tier mean monthly orders are lower than Mid-tier mean monthly orders. However, the test does not establish what causes this difference. Price-tier patterns may reflect other factors such as city or restaurant mix; cause unknown. Correlation should not be interpreted as causation.

### Resolution

Prioritise **Biryani, South Indian and Mughlai** under the base investment model. Biryani ranks first with a score of **0.8050** and mean monthly orders of **590.3534** across 116 restaurants. South Indian ranks second with a score of **0.3730**, while Mughlai ranks third at **0.2326**. Biryani is the only cuisine appearing in the top three across all four scoring scenarios.

South Indian is a conditional, demand-led recommendation, while Mughlai is a provisional, headroom-led recommendation. Neither is consistently selected across alternative weighting scenarios. The narrow score gap between Mughlai and Desserts, approximately 0.0263, makes the third recommendation particularly uncertain.

**Next step:** By **15 January 2027**, the Category Lead should commission validation of Biryani and South Indian supply opportunities and compare Mughlai with Desserts using current operational data. Before committing funding, obtain INR-denominated estimates of restaurant acquisition costs, onboarding costs and expected incremental contribution for each recommended cuisine.
