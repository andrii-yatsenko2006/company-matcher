def get_metrics(merged, d1_grouped, d2_grouped):
    """Calculate match rate, unmatched records, and one-to-many match rates."""
    names_d1 = set(d1_grouped['clean_name'])
    names_d2 = set(d2_grouped['clean_name'])

    total_d1 = len(names_d1)
    matched_count = len(names_d1.intersection(names_d2))
    total_unique = len(names_d1.union(names_d2))

    one_to_many = (merged[merged['custname_d2'].notna()].groupby('clean_name').size() > 1).sum()

    return {
        "Match Rate": f"{(matched_count / total_d1 * 100):.2f}%",
        "Unmatched Records": f"{((total_unique - matched_count) / total_unique * 100):.2f}%",
        "One-to-many Matches": f"{(one_to_many / total_d1 * 100):.2f}%"
    }