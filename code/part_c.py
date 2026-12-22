import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

from pathlib import Path
import pandas as pd

from part_a import build_clean_data
from helpers import fmt


# --------------------------------------------------
# 1. Rebuild the cleaned Tier-1 dataset
# --------------------------------------------------

df, part_a_results, quality_counts = build_clean_data()

output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)


# --------------------------------------------------
# 2. Rebuild the full-precision cuisine table
# --------------------------------------------------

cuisine_table = (
    df.groupby("cuisine")
    .agg(
        restaurants=("restaurant_id", "count"),
        total_orders=("monthly_orders", "sum"),
        mean_orders=("monthly_orders", "mean"),
        mean_rating=("rating", "mean"),
    )
    .reset_index()
)

print("Number of cuisines:", len(cuisine_table))
print("\nCuisine table:")
print(cuisine_table)


# --------------------------------------------------
# 3. Calculate z-scores for the three metrics
# --------------------------------------------------

cuisine_table["z_mean_orders"] = (
    cuisine_table["mean_orders"] - cuisine_table["mean_orders"].mean()
) / cuisine_table["mean_orders"].std()

cuisine_table["z_mean_rating"] = (
    cuisine_table["mean_rating"] - cuisine_table["mean_rating"].mean()
) / cuisine_table["mean_rating"].std()

cuisine_table["z_restaurants"] = (
    cuisine_table["restaurants"] - cuisine_table["restaurants"].mean()
) / cuisine_table["restaurants"].std()


print("\nCuisine table with z-scores:")
print(
    cuisine_table[
        [
            "cuisine",
            "z_mean_orders",
            "z_mean_rating",
            "z_restaurants",
        ]
    ]
)



# --------------------------------------------------
# 4. Calculate the base investment score
# --------------------------------------------------

cuisine_table["score"] = (
    0.50 * cuisine_table["z_mean_orders"]
    + 0.30 * cuisine_table["z_mean_rating"]
    - 0.20 * cuisine_table["z_restaurants"]
)

# Rank cuisines by investment score
cuisine_table = cuisine_table.sort_values(
    "score", ascending=False
).reset_index(drop=True)

print("\nBase investment ranking:")
print(
    cuisine_table[
        [
            "cuisine",
            "mean_orders",
            "mean_rating",
            "restaurants",
            "score",
        ]
    ]
)


# --------------------------------------------------
# 5. C.2 — Sensitivity analysis
# --------------------------------------------------

# Define the three alternative weighting scenarios
weight_sets = {
    "demand": (0.70, 0.20, -0.10),
    "quality": (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40),
}

# Store the top three cuisines for each scenario
scenario_top3 = {}

for scenario, weights in weight_sets.items():

    w_orders, w_rating, w_restaurants = weights

    # Calculate alternative score
    scenario_scores = (
        w_orders * cuisine_table["z_mean_orders"]
        + w_rating * cuisine_table["z_mean_rating"]
        + w_restaurants * cuisine_table["z_restaurants"]
    )

    # Rank cuisines for this scenario
    scenario_ranking = cuisine_table.assign(
        scenario_score=scenario_scores
    ).sort_values(
        "scenario_score", ascending=False
    )

    # Save the top three cuisines in rank order
    scenario_top3[scenario] = (
        scenario_ranking["cuisine"].head(3).tolist()
    )

    print(f"\nTop three — {scenario.title()}:")
    print(scenario_top3[scenario])


# 6. Identify cuisines stable across all four rankings

base_top3 = cuisine_table["cuisine"].head(3).tolist()

stable_in_all_four = [
    cuisine for cuisine in base_top3
    if all(cuisine in scenario_top3[scenario] for scenario in scenario_top3)
]

print("\nBase top three:", base_top3)
print("Stable in all four rankings:", stable_in_all_four)
print("Number of stable cuisines:", len(stable_in_all_four))


# 7. Save the full-precision cuisine scores
score_table = cuisine_table[
    [
        "cuisine",
        "z_mean_orders",
        "z_mean_rating",
        "z_restaurants",
        "score",
    ]
]

score_table.to_csv(output_dir / "part_c_scores.csv", index=False, float_format="%.4f")


# 8. Save the Part C results
results = {
    "pick_1": base_top3[0],
    "pick_2": base_top3[1],
    "pick_3": base_top3[2],
    "pick_1_score": fmt(cuisine_table.iloc[0]["score"]),
    "pick_2_score": fmt(cuisine_table.iloc[1]["score"]),
    "pick_3_score": fmt(cuisine_table.iloc[2]["score"]),
    "top3_demand": "; ".join(scenario_top3["demand"]),
    "top3_quality": "; ".join(scenario_top3["quality"]),
    "top3_headroom": "; ".join(scenario_top3["headroom"]),
    "stable_in_all_four": "; ".join(stable_in_all_four) if stable_in_all_four else "none",
    "count_stable_in_all_four": len(stable_in_all_four),
}

with open(output_dir / "part_c_results.txt", "w") as file:
    for key, value in results.items():
        file.write(f"{key} = {value}\n")

print("\nPart C outputs saved successfully.")