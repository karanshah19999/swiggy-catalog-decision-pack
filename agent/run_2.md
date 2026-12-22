# Guided Run 2 — Uploaded-Files Experiment

## 1. Experiment setup

A new ChatGPT Temporary Chat was used for the guided experiment.

The following two files were uploaded before asking the business question:

- `agent/agent_spec.md`
- `agent/grounding_pack.md`

The assistant was instructed to follow the agent specification and treat the grounding pack as its authoritative source of project facts. Both files and the accompanying instructions were provided together in the first message.

## 2. Exact chat message

Read both attached files carefully.

Treat `agent_spec.md` as your operating instructions and `grounding_pack.md` as your authoritative source of project facts.

Follow the specified role, audience, output format, tone, decision guidelines and guardrails.

Do not introduce external facts, figures or assumptions. If information is unavailable in the grounding pack, explicitly say so.

After reviewing both files, answer this question:

Which three cuisines should Swiggy's category team invest in next, and how sure are we?

## 3. Assistant response (verbatim)

# **Swiggy Category Investment Recommendation**

## **1. Executive recommendation**

The category team should prioritise **Biryani, South Indian and Mughlai** for the next round of catalog investment, based on the project's base investment-scoring model.



Strongest recommendation

**Biryani**





More conditional

**South Indian and Mughlai**



| Rank | Cuisine          | Investment score | Average monthly orders | Average rating | Restaurants |
| ---- | ---------------- | ---------------- | ---------------------- | -------------- | ----------- |
| 1    | **Biryani**      | **0.8050**       | 590.3534               | 4.1004         | 116         |
| 2    | **South Indian** | **0.3730**       | 442.5410               | 4.1838         | 122         |
| 3    | **Mughlai**      | **0.2326**       | 332.2267               | 4.2032         | 75          |

The recommendation follows the base model, which weights:

- Average monthly orders: 50%
- Average rating: 30%
- Restaurant count: -20%

The negative restaurant-count weighting means the model gives some preference to cuisines with fewer existing restaurants, alongside demand and quality.

## **2. Supporting evidence**

### **Biryani — clear first priority**

- Highest average monthly orders: **590.3534**.
- Average rating: **4.1004**.
- 116 restaurants in the dataset.
- Investment score: **0.8050**, substantially ahead of the other recommendations.

Biryani also performs particularly well in the Mid price tier:

- Biryani | Mid records average monthly orders of **627.2469** across 81 restaurants.
- It is the strongest cuisine-and-price-tier combination in the analysis.

This makes Biryani the most compelling starting point for catalog investment.

### **South Indian — strong second priority**

- Average monthly orders: **442.5410**.
- Average rating: **4.1838**.
- 122 restaurants.
- Investment score: **0.3730**.

South Indian combines relatively strong average demand with a higher average rating than Biryani.

It also appears in the top three under the demand scenario, supporting its relevance when demand receives greater emphasis.

### **Mughlai — third priority, but less decisive**

- Average monthly orders: **332.2267**.
- Average rating: **4.2032**.
- 75 restaurants.
- Investment score: **0.2326**.

Mughlai has the highest average rating among the three recommendations and the smallest restaurant count.

Its third-place position is less secure, however. Desserts scores **0.2063**, leaving a difference of only **0.0263**.

This is a narrow margin and should not be interpreted as decisive evidence that Mughlai is a substantially better investment than Desserts.

## **3. Confidence and sensitivity**

The most important qualification is that the recommendations change when the scoring weights change.

| Scoring scenario | Top three cuisines                  |
| ---------------- | ----------------------------------- |
| Base model       | Biryani, South Indian, Mughlai      |
| Demand-focused   | Biryani, North Indian, South Indian |
| Quality-focused  | Desserts, Bakery, Biryani           |
| Headroom-focused | Biryani, Mughlai, Bakery            |

Stable across all scenarios

**Biryani is the only cuisine appearing in the top three across all four rankings.**

The implications are:

- **Biryani:** High confidence within the project's model. Its position is robust to alternative weighting assumptions.
- **South Indian:** Moderate confidence. It appears in the base and demand-focused rankings, but not the quality- or headroom-focused rankings.
- **Mughlai:** Lower confidence. It appears in the base and headroom-focused rankings, but not the demand- or quality-focused rankings.

The third recommendation is particularly sensitive to the scoring assumptions.

My interpretation: the evidence supports Biryani as a consistent priority, while South Indian and Mughlai are conditional recommendations rather than universally robust choices.

## **4. Risks and limitations**

Several limitations should influence the investment decision.

**A. Synthetic dataset**

The dataset is constructed and does not represent actual Swiggy operational performance. The findings cannot be treated as evidence of current customer demand or market opportunity.

**B. Single monthly snapshot**

The analysis covers one monthly snapshot. It cannot establish seasonality, sustained growth, repeat purchasing or long-term demand.

**C. Restaurant count is not proof of market headroom**

Mughlai's 75 restaurants may indicate a potential opportunity under the scoring model. However, a smaller restaurant count does not establish unmet demand or commercial viability.

**D. Statistical evidence is not investment evidence**

The hypothesis tests provide useful context:

| Comparison       | Group averages       | P-value            | Decision at α = 0.05 |
| ---------------- | -------------------- | ------------------ | -------------------- |
| Premium vs Mid   | 325.3695 vs 433.1409 | 0.0000 (displayed) | Reject null          |
| Pizza vs Mughlai | 332.1134 vs 332.2267 | 0.4979             | Fail to reject null  |

Interpretation:

- Premium and Mid have statistically significant differences in mean monthly orders. Mid has the higher observed mean.
- Pizza and Mughlai do not show a statistically significant difference in mean monthly orders. This does not prove that their means are equal.

Neither test directly establishes which cuisine will deliver the highest return on investment.

**E. Missing commercial information**

The grounding pack does not provide:

- Cuisine-level contribution margins.
- Customer acquisition or retention costs.
- Historical cuisine-level order trends.
- City-level cuisine demand.
- Restaurant onboarding costs.
- Actual incremental revenue or investment returns.

Consequently, an ROI estimate or financial business case cannot be established from the supplied evidence.

## **5. Suggested next step**

I recommend a staged validation exercise before committing significant catalog investment.

| Priority | Recommended action                                                                |
| -------- | --------------------------------------------------------------------------------- |
| 1        | Validate Biryani demand across individual cities and historical periods.          |
| 2        | Assess South Indian's demand consistency and commercial feasibility.              |
| 3        | Compare Mughlai against Desserts before finalising the third investment priority. |
| 4        | Validate restaurant supply, customer preferences and contribution margins.        |
| 5        | Recalculate the investment ranking using validated operational data.              |

## **Final decision**

# **Recommended investment order**

# **01**

**Biryani**

High confidence within the model

Strongest score and robust across all scenarios.

# **02**

**South Indian**

Moderate confidence

Strong demand performance, but sensitive to scoring weights.

# **03**

**Mughlai**

Lower confidence

Narrow advantage over Desserts and sensitive to alternative weights.

**Overall conclusion:** Biryani is the strongest and most defensible investment priority. South Indian is a reasonable second choice. Mughlai should remain the provisional third choice, with Desserts explicitly considered as an alternative.

These are evidence-based recommendations from a synthetic, single-month dataset, not confirmed forecasts of actual Swiggy performance. Final investment approval should rest with the category management team.

## 4. Initial observation

The guided assistant recommended Biryani, South Indian and Mughlai, matching the Part C base investment ranking. It correctly identified Biryani as the only cuisine appearing in the top three across all four scoring scenarios and highlighted the narrow 0.0263 score gap between Mughlai and Desserts. The response used four decimal places for investment scores and supporting metrics, followed the agent specification and grounding pack, and acknowledged the limitations of the synthetic, single-month dataset.
