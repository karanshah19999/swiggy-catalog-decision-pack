# Part B — Findings

## (a) Cuisine performance

North Indian ranks first by total monthly orders, generating 97,609 orders across 192 restaurants. Biryani ranks first by mean monthly orders per restaurant, averaging 590.3534 orders across 116 restaurants. The two rankings differ because North Indian has a larger restaurant count and therefore generates greater combined order volume, while Biryani restaurants have higher average order volumes individually.

## (b) Price-tier and cuisine-price performance

The Mid price tier leads by average monthly orders, with 433.1409 orders per restaurant. The best-performing cuisine-and-price combination is Biryani | Mid, with 81 restaurants and an average of 627.2469 monthly orders. Only cells containing at least 10 restaurants were included in this comparison.

## (c) Test 1 — Premium vs Mid

The null hypothesis (H0) is that the mean monthly orders for Premium restaurants are greater than or equal to those for Mid restaurants: mean(Premium) ≥ mean(Mid). The alternative hypothesis (H1) is that Premium restaurants receive fewer monthly orders on average: mean(Premium) < mean(Mid).

The Premium mean is 325.3695 orders, compared with 433.1409 for Mid restaurants. The one-tailed Welch test produces a t-statistic of -6.6342, 414.6393 degrees of freedom, and a p-value displayed as 0.0000 (rounded to four decimal places). At the significance level alpha = 0.05, we reject H0 because the p-value is below 0.05. There is statistically significant evidence that Premium restaurants receive fewer orders on average than Mid restaurants.

A Type I error would mean concluding that Premium restaurants receive fewer orders on average than Mid restaurants when, in reality, their population mean orders are equal or Premium restaurants have higher mean orders. The business consequence could be that Swiggy underinvests in Premium-tier catalog coverage or redirects resources away from a tier that does not actually underperform. This could lead to a misallocation of catalog investment.

## (d) Test 2 — Pizza vs Mughlai

The null hypothesis (H0) is that the mean monthly orders for Pizza restaurants are greater than or equal to those for Mughlai restaurants: mean(Pizza) ≥ mean(Mughlai). The alternative hypothesis (H1) is that Pizza restaurants receive fewer monthly orders on average: mean(Pizza) < mean(Mughlai).

The Pizza mean is 332.1134 orders, compared with 332.2267 for Mughlai restaurants. The one-tailed Welch test produces a t-statistic of -0.0053, 159.8311 degrees of freedom, and a p-value of 0.4979. At alpha = 0.05, we fail to reject H0 because the p-value is greater than 0.05.

Failing to reject H0 is not proof that Pizza performs at least as well as Mughlai, nor does it establish that their average order volumes are equal. The test evaluates only the specific one-tailed alternative that Pizza restaurants receive fewer orders on average than Mughlai restaurants; it does not test whether Pizza performs better or whether the two cuisines are equivalent. The observed means are almost identical. The difference is 332.2267 − 332.1134 = 0.1133 monthly orders per restaurant, with Mughlai having the slightly higher observed mean. However, the result should be interpreted in the context of the available samples: 97 Pizza restaurants and 75 Mughlai restaurants. The test does not provide sufficient evidence to conclude that Pizza has lower average orders, but it also does not establish that no meaningful difference exists.

A Type II error would mean failing to detect that Pizza restaurants genuinely receive fewer orders on average than Mughlai restaurants when that difference actually exists. This remains a possibility because failing to reject H0 does not prove that the null hypothesis is true.

## (e) Lurking variable and causation

City distribution could be a lurking variable: Premium restaurants may be concentrated in cities with lower overall order volumes, which could help explain their lower average orders without price tier itself causing the difference. The results show an association between price tier and monthly orders, not evidence that price causes differences in demand.