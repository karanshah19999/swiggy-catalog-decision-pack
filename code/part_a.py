
import sys
sys.path.insert(0, ".")

import os
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt



def standardise_city(city):
    city = str(city).strip().lower()

    city_synonyms = {
        "bangalore": "Bengaluru",
        "bengaluru": "Bengaluru",

        "new delhi": "Delhi",
        "delhi": "Delhi",

        "bombay": "Mumbai",
        "mumbai": "Mumbai",

        "calcutta": "Kolkata",
        "kolkata": "Kolkata",

        "madras": "Chennai",
        "chennai": "Chennai"
    }

    if city in city_synonyms:
        return city_synonyms[city]

    return city.title()



def standardise_cuisine(cuisine):
    cuisine = str(cuisine).strip().lower()
    cuisine = cuisine.replace("-", " ")

    cuisine_synonyms = {
        "north indian": "North Indian",
        "south indian": "South Indian",
        "healthy bowls": "Healthy Bowls",
        "fastfood": "Fast Food",
        "fast food": "Fast Food"
    }

    if cuisine in cuisine_synonyms:
        return cuisine_synonyms[cuisine]

    return cuisine.title()



def standardise_chain(value):
    value = str(value).strip().lower()

    if value in ["yes", "y"]:
        return 1
    elif value in ["no", "n"]:
        return 0
    else:
        return 0



def build_clean_data():

    # 1. Load raw dataset
    df = load_csv("data/restaurants_raw.csv")

    raw_rows = len(df)

    # 2. Remove exact duplicates
    deduped = drop_exact_duplicates(df)

    rows_after_dedupe = len(deduped)
    duplicate_rows = raw_rows - rows_after_dedupe

    # 3. Count defects before replacing anything
    blank_rating = int(deduped["rating"].isna().sum())

    impossible_rating = int((deduped["rating"] > 5).sum())

    impossible_price = int(
        (deduped["price_for_two"] > 3000).sum()
    )

    negative_orders = int(
        (deduped["monthly_orders"] < 0).sum()
    )

    distinct_city_spellings_before = count_distinct(
        deduped["city"]
    )

    distinct_cuisine_spellings_before = count_distinct(
        deduped["cuisine"]
    )

    invalid_chain_values = int(
        (~deduped["is_chain"].isin(["Yes", "No"])).sum()
    )

    # 4. Standardise text
    deduped["city"] = deduped["city"].map(standardise_city)

    deduped["cuisine"] = deduped["cuisine"].map(
        standardise_cuisine
    )

    deduped["is_chain"] = deduped["is_chain"].map(
        standardise_chain
    )

    distinct_city_after = count_distinct(deduped["city"])
    distinct_cuisine_after = count_distinct(deduped["cuisine"])

    # 5. Calculate medians using valid values
    # These are calculated before replacing any impossible values.

    median_valid_rating = deduped.loc[
        deduped["rating"] <= 5, "rating"
    ].median()

    median_valid_price = deduped.loc[
        deduped["price_for_two"] <= 3000, "price_for_two"
    ].median()

    median_valid_orders = deduped.loc[
        deduped["monthly_orders"] >= 0, "monthly_orders"
    ].median()

    # 6. Replace impossible values
    deduped.loc[
        deduped["rating"] > 5, "rating"
    ] = median_valid_rating

    deduped.loc[
        deduped["price_for_two"] > 3000, "price_for_two"
    ] = median_valid_price

    deduped.loc[
        deduped["monthly_orders"] < 0, "monthly_orders"
    ] = median_valid_orders

    # 7. Fill blank ratings with the observed mean
    mean_rating_observed = deduped["rating"].mean()

    deduped["rating"] = deduped["rating"].fillna(
        mean_rating_observed
    )

    # 8. Keep only Tier-1 cities
    tier1_cities = [
        "Mumbai",
        "Delhi",
        "Bengaluru",
        "Hyderabad",
        "Chennai",
        "Kolkata",
        "Pune",
        "Ahmedabad"
    ]

    tier1 = deduped[
        deduped["city"].isin(tier1_cities)
    ].copy()

    tier1_rows = len(tier1)
    tier2_rows_excluded = rows_after_dedupe - tier1_rows

    # 9. Create price tiers
    def assign_price_tier(price):
        if price < 300:
            return "Budget"
        elif price < 600:
            return "Mid"
        elif price < 1000:
            return "Premium"
        else:
            return "Luxe"

    tier1["price_tier"] = tier1["price_for_two"].map(
        assign_price_tier
    )

    # 10. Calculate final KPIs
    chain_restaurants = int(
        (tier1["is_chain"] == 1).sum()
    )

    tier_counts = tier1["price_tier"].value_counts()

    total_monthly_orders = int(
        tier1["monthly_orders"].sum()
    )

    mean_monthly_orders = tier1["monthly_orders"].mean()

    mean_rating_clean = tier1["rating"].mean()

    # 11. Store results in the exact required order
    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_rating": blank_rating,
        "impossible_rating": impossible_rating,
        "impossible_price": impossible_price,
        "negative_orders": negative_orders,
        "distinct_city_spellings_before": distinct_city_spellings_before,
        "distinct_cuisine_spellings_before": distinct_cuisine_spellings_before,
        "distinct_city_after": distinct_city_after,
        "distinct_cuisine_after": distinct_cuisine_after,
        "median_valid_rating": median_valid_rating,
        "median_valid_price": median_valid_price,
        "median_valid_orders": median_valid_orders,
        "mean_rating_observed": mean_rating_observed,
        "tier1_rows": tier1_rows,
        "tier2_rows_excluded": tier2_rows_excluded,
        "chain_restaurants": chain_restaurants,
        "tier_Budget": int(tier_counts.get("Budget", 0)),
        "tier_Mid": int(tier_counts.get("Mid", 0)),
        "tier_Premium": int(tier_counts.get("Premium", 0)),
        "tier_Luxe": int(tier_counts.get("Luxe", 0)),
        "total_monthly_orders": total_monthly_orders,
        "mean_monthly_orders": mean_monthly_orders,
        "mean_rating_clean": mean_rating_clean
    }

    # Additional data-quality count for the data dictionary
    quality_counts = {
        "invalid_chain_values": invalid_chain_values
    }

    return tier1, results, quality_counts


if __name__ == "__main__":

    os.makedirs("outputs", exist_ok=True)

    # Generate cleaned dataset and results
    tier1, results, quality_counts = build_clean_data()

    # Write fingerprint
    raw = load_csv("data/restaurants_raw.csv")

    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"restaurants_raw.csv rows = {len(raw)}\n")
        f.write(
            f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n"
        )
        f.write(
            f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n"
        )

    # Write Part A results
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    # Display results
    print("\nPART A RESULTS")
    print("---------------------------")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")

    print("\nADDITIONAL DATA QUALITY COUNT")
    print(
        "invalid_chain_values =",
        quality_counts["invalid_chain_values"]
    )

    print("\nPart A completed successfully.")
