import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

from pathlib import Path
import pandas as pd

from part_a import build_clean_data
from helpers import fmt, welch_test


# --------------------------------------------------
# 1. Load the cleaned Tier-1 dataset from Part A
# --------------------------------------------------

df, part_a_results, quality_counts = build_clean_data()

output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)


# --------------------------------------------------
# 2. B.1 — Cuisine performance table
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
    .sort_values("total_orders", ascending=False)
)

cuisine_table.to_csv(
    output_dir / "part_b_cuisine_table.csv",
    index=False,
    float_format="%.4f"
)

# Highest cuisine by total orders
top_cuisine_by_total_orders = cuisine_table.iloc[0]["cuisine"]
top_cuisine_total_orders = cuisine_table.iloc[0]["total_orders"]

# Highest cuisine by average orders per restaurant
cuisine_by_mean = cuisine_table.sort_values(
    "mean_orders", ascending=False
).reset_index(drop=True)

top_cuisine_by_mean_orders = cuisine_by_mean.iloc[0]["cuisine"]
top_cuisine_mean_orders = cuisine_by_mean.iloc[0]["mean_orders"]


# --------------------------------------------------
# 3. B.1 — Price-tier performance table
# --------------------------------------------------

tier_table = (
    df.groupby("price_tier")
    .agg(
        restaurants=("restaurant_id", "count"),
        total_orders=("monthly_orders", "sum"),
        mean_orders=("monthly_orders", "mean"),
    )
    .reset_index()
    .sort_values("mean_orders", ascending=False)
)

tier_table.to_csv(
    output_dir / "part_b_tier_table.csv",
    index=False,
    float_format="%.4f"
)

top_price_tier_by_mean_orders = tier_table.iloc[0]["price_tier"]

# Average orders for each individual price tier
tier_means = (
    df.groupby("price_tier")["monthly_orders"]
    .mean()
)

mean_orders_Budget = tier_means["Budget"]
mean_orders_Mid = tier_means["Mid"]
mean_orders_Premium = tier_means["Premium"]
mean_orders_Luxe = tier_means["Luxe"]


# --------------------------------------------------
# 4. B.1 — Cuisine and price-tier cell table
# --------------------------------------------------

df["cell"] = df["cuisine"] + " | " + df["price_tier"]

cell_table = (
    df.groupby("cell")
    .agg(
        restaurants=("restaurant_id", "count"),
        mean_orders=("monthly_orders", "mean"),
    )
    .reset_index()
)

# Keep only cells with at least 10 restaurants
cell_table = cell_table[
    cell_table["restaurants"] >= 10
]

cell_table = cell_table.sort_values(
    "mean_orders", ascending=False
).reset_index(drop=True)

cell_table.to_csv(
    output_dir / "part_b_cell_table.csv",
    index=False,
    float_format="%.4f"
)

cells_with_10_or_more = len(cell_table)
best_cell = cell_table.iloc[0]["cell"]
best_cell_mean_orders = cell_table.iloc[0]["mean_orders"]


# --------------------------------------------------
# 5. B.2 — Statistical Test 1: Premium vs Mid
# --------------------------------------------------

a1 = df.loc[
    df["price_tier"] == "Premium", "monthly_orders"
]

b1 = df.loc[
    df["price_tier"] == "Mid", "monthly_orders"
]

test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p_one_tail = (
    welch_test(a1, b1)
)

alpha = 0.05

test1_reject_h0 = (
    "yes" if test1_p_one_tail < alpha else "no"
)


# --------------------------------------------------
# 6. B.2 — Statistical Test 2: Pizza vs Mughlai
# --------------------------------------------------

a2 = df.loc[
    df["cuisine"] == "Pizza", "monthly_orders"
]

b2 = df.loc[
    df["cuisine"] == "Mughlai", "monthly_orders"
]

test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p_one_tail = (
    welch_test(a2, b2)
)

test2_reject_h0 = (
    "yes" if test2_p_one_tail < alpha else "no"
)


# --------------------------------------------------
# 7. Write Part B results in the required key order
# --------------------------------------------------

results = [
    ("top_cuisine_by_total_orders", top_cuisine_by_total_orders),
    ("top_cuisine_total_orders", top_cuisine_total_orders),
    ("top_cuisine_by_mean_orders", top_cuisine_by_mean_orders),
    ("top_cuisine_mean_orders", top_cuisine_mean_orders),
    ("top_price_tier_by_mean_orders", top_price_tier_by_mean_orders),
    ("mean_orders_Budget", mean_orders_Budget),
    ("mean_orders_Mid", mean_orders_Mid),
    ("mean_orders_Premium", mean_orders_Premium),
    ("mean_orders_Luxe", mean_orders_Luxe),
    ("cells_with_10_or_more", cells_with_10_or_more),
    ("best_cell", best_cell),
    ("best_cell_mean_orders", best_cell_mean_orders),
    ("test1_mean_a", test1_mean_a),
    ("test1_mean_b", test1_mean_b),
    ("test1_t", test1_t),
    ("test1_df", test1_df),
    ("test1_p_one_tail", test1_p_one_tail),
    ("test1_reject_h0", test1_reject_h0),
    ("test2_mean_a", test2_mean_a),
    ("test2_mean_b", test2_mean_b),
    ("test2_t", test2_t),
    ("test2_df", test2_df),
    ("test2_p_one_tail", test2_p_one_tail),
    ("test2_reject_h0", test2_reject_h0),
]

with open(output_dir / "part_b_results.txt", "w") as file:
    for key, value in results:
        file.write(f"{key} = {fmt(value)}\n")


# --------------------------------------------------
# 8. Display confirmation
# --------------------------------------------------

print("Part B analysis completed successfully.")
print("\nGenerated files:")
print("outputs/part_b_results.txt")
print("outputs/part_b_cuisine_table.csv")
print("outputs/part_b_tier_table.csv")
print("outputs/part_b_cell_table.csv")

print("\nPart B results:")
for key, value in results:
    print(f"{key} = {fmt(value)}")
