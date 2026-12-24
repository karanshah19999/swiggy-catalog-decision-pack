# Chart Specification — Swiggy Cuisine Investment Decision

## Purpose

The dashboard will help Swiggy's category team understand demand and quality differences across cuisines, compare the base investment rankings, and assess whether the recommendations remain consistent when scoring priorities change.

All figures come from the project's synthetic dataset and committed output files. No external market figures are used.

---

## Common visual design conventions

All three charts will use a consistent, colour-blind-friendly palette with sufficient contrast. Hue will be used to distinguish categories, while saturation (light to dark) will represent ordered magnitude only where applicable. Binary values will use two distinct colours rather than a continuous gradient. No rainbow colour schemes will be used. Colour will reinforce the data rather than replace labels or numerical values.

## Chart 1 — Cuisine demand and quality relationship

**Question answered:** Do cuisines with higher average monthly orders per restaurant also tend to have higher average ratings?

- **Chart type:** Scatter plot.
- **Chart rule:** Relationship — a scatter plot is appropriate for examining the relationship between two quantitative variables.
- **Data source:** `outputs/part_c_scores.csv`.
- **X-axis:** Standardised mean monthly orders per restaurant (`z_mean_orders`), measured in standard deviations.
- **Y-axis:** Standardised mean cuisine rating (`z_mean_rating`), measured in standard deviations.
- **Marks:** Each point represents one cuisine.
- **Baseline:** Include zero reference lines on both axes. Zero represents the overall average for each standardised measure. This helps readers distinguish cuisines above and below the average.
- **Lie factor:** Keep both axes linear and show the full data range. Do not truncate the axes or exaggerate the apparent relationship.
- **Colour:** Use one neutral colour for all cuisine points and a single consistent accent hue to highlight the three base investment recommendations. Use hue only to distinguish meaningful categories, not to assign arbitrary colours to individual cuisines. If saturation is used to indicate an ordered magnitude, such as investment score, use a light-to-dark progression within the same hue. Use a colour-blind-friendly palette with sufficient contrast. Avoid rainbow colour schemes. Label all 12 points directly where practical.

### Table of values

| Cuisine | Mean orders z-score | Mean rating z-score |
|---|---:|---:|
| Biryani | 1.7766 | -0.0978 |
| South Indian | 0.7182 | 0.3220 |
| Mughlai | -0.0717 | 0.4192 |
| Desserts | -0.8798 | 2.0143 |
| Bakery | -0.7167 | 1.1836 |
| North Indian | 1.1897 | -0.2835 |
| Pizza | -0.0725 | -0.5402 |
| Healthy Bowls | -1.3747 | 0.6958 |
| Fast Food | 0.8845 | -1.5470 |
| Street Food | -0.4281 | -0.7859 |
| Chinese | 0.2725 | -1.1554 |
| Continental | -1.2979 | -0.2251 |

*Interpretation:* Biryani has a very strong demand signal, while Desserts and Bakery have stronger rating signals. This shows why demand and quality should be considered together rather than relying on either measure alone.

---

## Chart 2 — Base investment score by cuisine

**Question answered:** Which cuisines rank highest under the base investment scoring model?

- **Chart type:** Horizontal ranked bar chart.
- **Chart rule:** Comparison — a ranked bar chart makes it easy to compare investment scores across cuisines.
- **Data source:** `outputs/part_c_scores.csv`.
- **X-axis:** Base investment score (standardised weighted index; no physical unit).
- **Y-axis:** Cuisine.
- **Sorting:** Descending order of investment score.
- **Baseline:** Zero baseline. Positive and negative scores must both be visible because zero separates cuisines with positive and negative model scores.
- **Lie factor:** Show the complete range of scores, including negative values. Use a consistent linear scale and do not truncate the axis.
- **Colour:** Use a neutral colour for all cuisine bars and one consistent accent hue to highlight the three recommended cuisines: Biryani, South Indian and Mughlai. Use saturation (light to dark) only if showing an ordered magnitude such as investment score; higher scores may use a stronger shade of the same hue. Do not use different hues for every cuisine. Ensure the palette is colour-blind-friendly, has sufficient contrast and does not use rainbow colours. Use direct labels where practical.

### Table of values

| Rank | Cuisine | Investment score |
|---:|---|---:|
| 1 | Biryani | 0.8050 |
| 2 | South Indian | 0.3730 |
| 3 | Mughlai | 0.2326 |
| 4 | Desserts | 0.2063 |
| 5 | Bakery | 0.1634 |
| 6 | North Indian | 0.0914 |
| 7 | Pizza | -0.1612 |
| 8 | Healthy Bowls | -0.2448 |
| 9 | Fast Food | -0.2628 |
| 10 | Street Food | -0.2928 |
| 11 | Chinese | -0.3842 |
| 12 | Continental | -0.5259 |

*Interpretation:* Biryani ranks first, followed by South Indian and Mughlai. However, Mughlai's lead over Desserts is only approximately 0.0263 score points, making the third recommendation less decisive.

*Note: The investment score is a relative model output, not a percentage, revenue forecast or expected financial return.*

---

## Chart 3 — Sensitivity across investment scenarios

**Question answered:** Which cuisines remain in the top three when the scoring weights and investment priorities change?

- **Chart type:** Binary heatmap / scenario comparison matrix.
- **Chart rule:** Comparison — the matrix compares top-three selection across four alternative scoring scenarios.
- **Data source:** `outputs/part_c_results.txt` and the scenario rankings generated by Part C.
- **X-axis:** Scoring scenario — Base, Demand, Quality and Headroom.
- **Y-axis:** Cuisine, ordered by the base investment ranking.
- **Cell values:** 1 means the cuisine appears in that scenario's top three; 0 means it does not.
- **Baseline:** A conventional zero axis is not applicable because the chart displays binary membership rather than continuous measurements. Use a fixed 0–1 scale for all cells.
- **Lie factor:** Keep the same 0–1 scale and colour intensity across every scenario. Do not change the selection threshold or colour scale between columns.
- **Colour:** Use a colour-blind-friendly, two-colour palette to distinguish selected (1) from not selected (0). Use hue to distinguish these two categories and keep the colours consistent across all four scenarios. Since the values are binary, saturation should not imply additional magnitude. Maintain sufficient contrast between the two states and avoid rainbow colour schemes.

### Table of values

| Cuisine | Base | Demand | Quality | Headroom |
|---|---:|---:|---:|---:|
| Biryani | 1 | 1 | 1 | 1 |
| South Indian | 1 | 1 | 0 | 0 |
| Mughlai | 1 | 0 | 0 | 1 |
| Desserts | 0 | 0 | 1 | 0 |
| Bakery | 0 | 0 | 1 | 1 |
| North Indian | 0 | 1 | 0 | 0 |
| Pizza | 0 | 0 | 0 | 0 |
| Healthy Bowls | 0 | 0 | 0 | 0 |
| Fast Food | 0 | 0 | 0 | 0 |
| Street Food | 0 | 0 | 0 | 0 |
| Chinese | 0 | 0 | 0 | 0 |
| Continental | 0 | 0 | 0 | 0 |

*Interpretation:* Biryani is the only cuisine selected in all four scenarios. South Indian and Mughlai are in the base top three, but their selection changes under alternative scoring priorities. This makes Biryani the most robust recommendation and highlights the need to validate the third choice.

---

## Dashboard layout and interaction

The dashboard will use a **tiled layout** so the three charts can be viewed together without floating or overlapping elements.

1. **Top-left — Chart 1:** The demand and quality scatter plot provides context on how cuisines differ across the two performance measures.
2. **Top-right — Chart 2:** The investment score ranking communicates the base recommendation and allows readers to compare all 12 cuisines.
3. **Bottom — Chart 3:** The sensitivity matrix shows whether the recommendations remain in the top three under alternative scoring priorities.

**Chart acting as a filter:** Chart 2, the investment score ranking, will act as the cuisine-selection filter. Selecting a cuisine will highlight that cuisine in Chart 1 and Chart 3, allowing the reader to trace its demand, quality and scenario performance.

**Filter provided to the reader:** A scenario selector with Base, Demand, Quality and Headroom options. Selecting a scenario will update the scenario comparison and top-three selection shown in Chart 3. Chart 2 will continue to display the base investment scores because the committed score output contains the base scores, not separate scores for each alternative scenario. All 12 cuisines should remain accessible rather than hiding lower-ranked options by default.

### Main takeaway

The dashboard should communicate that Biryani has the strongest base investment score and is the only cuisine consistently appearing in the top three across all four scenarios. South Indian ranks second in the base model, while Mughlai ranks third but has only a narrow lead over Desserts. The recommendations are therefore strongest for Biryani, while the second and third choices require further validation.