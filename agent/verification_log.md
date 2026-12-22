# Verification Log — Baseline and Guided Runs

## 1. Run 1 claim verification

I checked specific claims from the brief-compliant guided assistant response against the committed project outputs rather than relying on the assistant's interpretation alone. This run followed the required sequence of providing the agent specification and grounding pack in the first message, then asking the business question in a second message.

| # | Claim made by guided assistant | Source file | Verified project value | Verdict |
|---|---|---|---|---|
| 1 | Biryani ranked first, with an investment score of 0.8050. | `outputs/part_c_scores.csv` | 0.8050 | Supported |
| 2 | South Indian ranked second, with an investment score of 0.3730. | `outputs/part_c_scores.csv` | 0.3730 | Supported |
| 3 | Mughlai ranked third, with an investment score of 0.2326. | `outputs/part_c_scores.csv` | 0.2326 | Supported |
| 4 | Biryani had average monthly orders of 590.3534, an average rating of 4.1004 and 116 restaurants. | `outputs/part_b_cuisine_table.csv` | 590.3534 orders; 4.1004 rating; 116 restaurants | Supported |
| 5 | South Indian had average monthly orders of 442.5410 and an average rating of 4.1838. | `outputs/part_b_cuisine_table.csv` | 442.5410 orders; 4.1838 rating | Supported |
| 6 | South Indian had the highest average rating among the three recommended cuisines. | `outputs/part_b_cuisine_table.csv` | Mughlai = 4.2032; South Indian = 4.1838; Biryani = 4.1004 | Contradicted |
| 7 | Mughlai had an average rating of 4.2032 and 75 restaurants. | `outputs/part_b_cuisine_table.csv` | 4.2032 rating; 75 restaurants | Supported |
| 8 | Only Biryani remained in the top three across all four scoring scenarios. | `outputs/part_c_results.txt` | `stable_in_all_four = Biryani`; count = 1 | Supported |
| 9 | Mughlai's score lead over Desserts was 0.0263. | `outputs/part_c_scores.csv` | Mughlai = 0.2326; Desserts = 0.2063; gap = 0.0263 | Supported |
| 10 | Premium and Mid restaurants have significantly different mean orders; Pizza and Mughlai show no significant evidence of different means. | `outputs/part_b_results.txt` | One-tailed tests: Premium < Mid supported (p = 0.0000 as displayed); Pizza < Mughlai not shown (p = 0.4979) | Imprecise |

**Run 1 verification:** The base investment rankings, supporting metrics and sensitivity findings checked above are consistent with the committed project outputs, except for the South Indian rating comparison. The assistant also described both one-tailed Welch tests as tests of difference. The results only support that Premium mean orders are lower than Mid, and do not show that Pizza mean orders are lower than Mughlai.

Verdict: One factual error and one imprecise interpretation identified.

## 2. Run 2 claim verification

I separately checked the earlier uploaded-files guided response against the committed project outputs. In this experiment, the agent specification and grounding pack were uploaded together with instructions before asking the business question.

| # | Claim made by guided assistant | Source file | Verified project value | Verdict |
|---|---|---|---|---|
| 1 | Biryani ranked first, with an investment score of 0.8050. | `outputs/part_c_scores.csv` | 0.8050 | Supported |
| 2 | South Indian ranked second, with a score of 0.3730. | `outputs/part_c_scores.csv` | 0.3730 | Supported |
| 3 | Mughlai ranked third, with a score of 0.2326. | `outputs/part_c_scores.csv` | 0.2326 | Supported |
| 4 | Biryani was the only cuisine appearing in the top three under all four scoring scenarios. | `outputs/part_c_results.txt` | `stable_in_all_four = Biryani`; count = 1 | Supported |
| 5 | Mughlai's lead over Desserts was narrow. | `outputs/part_c_scores.csv` | Mughlai = 0.2326; Desserts = 0.2063; gap = 0.0263 | Supported |
| 6 | Biryani had average monthly orders of 590.3534 and an average rating of 4.1004. | `outputs/part_b_cuisine_table.csv` | Biryani: mean orders = 590.3534; mean rating = 4.1004 | Supported |
| 7 | South Indian had average monthly orders of 442.5410 and an average rating of 4.1838. | `outputs/part_b_cuisine_table.csv` | South Indian: mean orders = 442.5410; mean rating = 4.1838 | Supported |
| 8 | Mughlai had the highest average rating among the three recommendations and 75 restaurants. | `outputs/part_b_cuisine_table.csv` | Mughlai: mean rating = 4.2032; restaurants = 75 | Supported |
| 9 | The Pizza and Mughlai comparison did not show a statistically significant difference. | `outputs/part_b_results.txt` | One-tailed test of Pizza < Mughlai; p = 0.4979; fail to reject the null hypothesis | Imprecise |
| 10 | Premium restaurants had lower mean orders than Mid restaurants. | `outputs/part_b_results.txt` | Premium = 325.3695; Mid = 433.1409; p = 0.0000 as displayed | Supported |

**Run 2 verification:** I checked the guided response's investment rankings, supporting metrics, sensitivity findings, statistical interpretations and stated limitations against the committed output files. No numerical discrepancies or unsupported external market figures were identified in the claims checked for Run 2.

**Interpretation limitation:** The Run 2 response described the Pizza–Mughlai result as showing no statistically significant difference. Because the underlying test is one-tailed, the more precise conclusion is that it did not find statistically significant evidence that Pizza restaurants had lower mean monthly orders than Mughlai restaurants. This does not establish equality or rule out a difference in the opposite direction.

Verdict: No numerical discrepancies identified; one imprecise statistical interpretation.

## 3. Defects and limitations identified

### Baseline run

**Defect 1 — Recommendations not supported by the project data**

The baseline assistant recommended Korean, Mexican and Pahari cuisines. These cuisines do not appear among the 12 cuisines in the project's cleaned dataset or the Part C investment rankings. The response therefore provided recommendations that could not be justified using the project's analysis.

Verdict: Unsupported.

**Defect 2 — External market figures not in the grounding pack**

The baseline response introduced market figures such as 17× growth, 16 million orders and 9× growth. These figures do not appear in the committed project outputs or the authoritative grounding pack. They could not be independently verified using the evidence supplied for this project.

Verdict: Unsupported.

**Defect 3 — Unsupported budget allocation**

The baseline proposed a 40% / 35% / 25% investment allocation without supporting data on budgets, costs, margins or expected returns. The project analysis does not establish an appropriate financial allocation.

Verdict: Unsupported.

### Guided runs

**Limitation 4 — Subjective confidence labels in Run 2**

The guided assistant in Run 2 used labels such as High, Moderate and Lower confidence. These labels communicate the relative strength and robustness of the recommendations within the project's scoring scenarios, but they are not probabilities or statistically calibrated confidence estimates produced by the model. The sensitivity results and narrow score gap between Mughlai and Desserts should be considered when interpreting these labels.

Verdict: Qualitative judgement, not statistical confidence.

**Defect 5 — Incorrect comparison of average ratings in Run 1**

In both its initial strategic interpretation and its detailed recommendation, the Run 1 assistant described South Indian as having the highest average rating among the three recommended cuisines. The committed project outputs show that Mughlai has the highest average rating at 4.2032, followed by South Indian at 4.1838 and Biryani at 4.1004. The assistant correctly identified Mughlai as having the highest rating elsewhere in its second response, making this an internal inconsistency as well as a factual error.

Verdict: Contradicted by project outputs; the same error was repeated twice in Run 1.

**Defect 6 — Mischaracterisation of Biryani's restaurant count in Run 1**

The Run 1 assistant described Biryani's 116 restaurants as a "relatively limited restaurant count". However, the cleaned Tier-1 dataset contains 1,257 restaurants across 12 cuisines, giving an average of 104.75 restaurants per cuisine. Biryani's count is therefore 11.25 above the overall average. The description is misleading when assessed against this dataset-wide benchmark.

Verdict: Contradicted by the dataset-wide average.

## 4. Baseline-versus-guided comparison

The baseline response introduced cuisine recommendations, market figures and a budget allocation that were unsupported by the project data, whereas the brief-compliant guided response in Run 1 used the supplied specification and grounding pack to produce the correct base ranking, supporting metrics and sensitivity findings. However, Run 1 still incorrectly identified South Indian as having the highest average rating among the three recommended cuisines; the committed outputs show that Mughlai's rating is higher. The dataset, analytical calculations and project outputs did not change between the experiments; the grounding pack changed the assistant's access to project-specific evidence and decision rules, but did not eliminate interpretation errors or establish commercial returns.

## 5. Post-run correction

After both guided runs, part_b_cuisine_table.csv was added as a source for facts 20–22 in grounding_pack.md; no values changed.
