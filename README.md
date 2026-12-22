# Swiggy Restaurant Catalog Decision Pack

## Project Overview

This project analyses restaurant catalog data to understand which cuisines and price tiers are associated with higher monthly orders and which three cuisines should receive greater catalog investment.

The project was completed as part of the BITSoM Business Analytics with Generative and Agentic AI capstone.

**Important:** The dataset is synthetic and does not represent actual Swiggy operational data.

## Project Objectives

1. Clean and validate the restaurant dataset.
2. Analyse cuisine-level and price-tier order patterns.
3. Test selected business claims using Welch's t-tests.
4. Develop a weighted investment scoring model to rank cuisines.
5. Test recommendation stability under alternative scoring priorities.
6. Produce an evidence-grounded recommendation and supporting decision documents.

## Repository Structure

```text
swiggy-catalog-decision-pack/
│
├── README.md
├── requirements.txt
├── generate_data.py
├── helpers.py
│
├── code/
│   ├── part_a.py
│   ├── part_b.py
│   └── part_c.py
│
├── outputs/
│   ├── fingerprint.txt
│   ├── part_a_results.txt
│   ├── part_b_results.txt
│   ├── part_b_cuisine_table.csv
│   ├── part_b_tier_table.csv
│   ├── part_b_cell_table.csv
│   ├── part_c_results.txt
│   └── part_c_scores.csv
│
├── docs/
│   ├── kpi_tree.md
│   ├── data_dictionary.md
│   ├── part_b_findings.md
│   ├── part_c_findings.md
│   ├── chart_spec.md
│   └── executive_memo.md
│
└── agent/
    ├── agent_spec.md
    ├── grounding_pack.md
    ├── baseline_run.md
    ├── run_1.md
    ├── run_2.md
    └── verification_log.md
```

The `data/` directory is generated locally and excluded from the final repository.

## Dataset Fingerprint

The generated raw dataset has the following fingerprint:

```text
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

After generating the raw dataset with `generate_data.py` and running `code/part_a.py`, the fingerprint is written to `outputs/fingerprint.txt`. The values must match the three reference lines above.

## Methodology

### Part A — Data Cleaning

- **Remove exact duplicates:** Exact duplicate records are removed while retaining the first occurrence. This prevents identical records from being counted more than once without arbitrarily discarding distinct records.
- **Count data-quality defects:** Defects are counted after deduplication but before replacement. This preserves an accurate record of the original quality issues rather than allowing cleaning to hide them.
- **Standardise city names:** Inconsistent city spellings are mapped to canonical names so records from the same city are grouped consistently.
- **Standardise cuisine names:** Inconsistent cuisine spellings are mapped to canonical names so the same cuisine is not split across multiple categories, which would distort comparisons.
- **Standardise chain indicators:** Values are converted to lowercase and trimmed of surrounding whitespace. `yes` and `y` are mapped to 1 (chain), while `no` and `n` are mapped to 0 (non-chain). Unrecognised values are also mapped to 0, with non-standard values counted separately for data-quality reporting.
- **Replace impossible ratings:** Ratings above 5 are replaced with the median of ratings at or below 5, calculated on the deduplicated full dataset before replacement. This prevents values exceeding the rating scale from distorting subsequent analysis.
- **Replace invalid prices:** Prices above the permitted limit are replaced with the median of valid prices calculated on the deduplicated full dataset before replacement. This limits the influence of invalid extreme values on the replacement.
- **Replace negative monthly orders:** Negative order values are replaced with the median of valid monthly orders calculated on the deduplicated full dataset before replacement. This provides a representative replacement without allowing invalid negative values to distort the statistic.
- **Fill missing ratings:** Blank ratings are filled using the observed mean rating calculated after invalid ratings have been replaced. This retains otherwise usable restaurant records while ensuring impossible ratings do not distort the mean.
- **Create the Tier-1 dataset:** The analysis is restricted to the specified Tier-1 cities to maintain the project scope and ensure comparisons use the required geographic subset.
- **Classify price tiers:** Restaurants are classified into Budget, Mid, Premium and Luxe categories using the project-defined price thresholds. Applying consistent thresholds makes price-tier comparisons reproducible and avoids subjective classification.

All invalid-value medians are calculated on the deduplicated full dataset before replacement. The observed mean rating used to fill blanks is calculated after invalid ratings have been replaced.

### Part B — Diagnose and Test

- Compare total and average monthly orders across cuisines.
- Analyse order patterns across price tiers and cuisine-price combinations.
- Conduct two one-tailed Welch's t-tests at a significance level of 0.05.
- Document statistical findings, limitations and potential lurking variables.

### Part C — Investment Scoring

Rank 12 cuisines using the base scoring formula:

`0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants`

Test recommendation stability using alternative demand, quality and headroom scoring weights.

### Part D — Decision Pack

- Define an AI agent specification and grounding pack.
- Compare baseline and guided AI responses.
- Verify AI-generated claims against project outputs.
- Specify dashboard charts.
- Prepare an executive investment recommendation memo.

## How to Run

### 1. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate the dataset

```bash
python generate_data.py
```

### 4. Run the analysis

Run each script from the repository root:

```bash
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

The scripts generate the corresponding analysis results and CSV outputs in the `outputs/` directory.
Part A also writes the raw dataset fingerprint to `outputs/fingerprint.txt` for reproducibility checks.

## Key Findings

The base investment scoring model recommends:

1. **Biryani** — investment score: 0.8050
2. **South Indian** — investment score: 0.3730
3. **Mughlai** — investment score: 0.2326

Biryani is the only cuisine that remains in the top three across all four scoring scenarios.

Mughlai's lead over Desserts is relatively narrow, indicating that the third recommendation requires further validation.

## Limitations

- The dataset is synthetic and should not be interpreted as actual Swiggy performance.
- The analysis represents a single monthly snapshot.
- Statistical associations do not establish causation.
- The investment scores are relative model outputs, not financial return forecasts.
- Actual investment decisions require additional operational and financial validation.

## AI Assistance Disclosure

ChatGPT provided step-by-step guidance during the development and debugging of `code/part_a.py`, `code/part_b.py` and `code/part_c.py`. This included assistance with data-cleaning logic, statistical tests, investment scoring calculations, output formatting and interpretation. ChatGPT also assisted with reviewing and refining project documentation.

The analysis scripts were executed and the resulting outputs were checked as part of the project workflow. `generate_data.py` and `helpers.py` were retained as supplied in the project brief.

## Reproducibility

All analysis scripts, project documentation and generated result files are included in this repository. The dataset can be regenerated using `generate_data.py`.

## Conclusion

The project provides a structured, data-driven approach to identifying cuisine investment priorities. Biryani is the most robust recommendation, while South Indian and Mughlai are the next priorities under the base scoring model.