import pandas as pd
from src.cleaner import normalize_name, normalize_address


def match_companies(df1, df2):
    """Match companies between datasets and calculate location overlaps."""

    # Pre-process Dataset 1
    df1['clean_name'] = df1['custname'].apply(normalize_name)
    df1['norm_loc'] = (df1['sStreet1'].fillna('') + df1['sCity'].fillna('') +
                       df1['sProvState'].fillna('') + df1['sPostalZip'].fillna('')).apply(normalize_address)
    df1['display_loc'] = df1['sStreet1'].fillna('') + ", " + df1['sCity'].fillna('') + ", " + df1['sProvState'].fillna(
        '')

    d1_grouped = df1.groupby('custname').agg({
        'clean_name': 'first',
        'custnmbr': 'first',
        'display_loc': lambda x: sorted(list(set(x))),
        'norm_loc': lambda x: list(set(x))
    }).reset_index()

    # Pre-process Dataset 2
    df2['clean_name'] = df2['custname'].apply(normalize_name)
    df2['norm_loc'] = (df2['address1'].fillna('') + df2['city'].fillna('') +
                       df2['state'].fillna('') + df2['zip'].fillna('')).apply(normalize_address)
    df2['display_loc'] = df2['address1'].fillna('') + ", " + df2['city'].fillna('') + ", " + df2['state'].fillna('')

    d2_grouped = df2.groupby('custname').agg({
        'clean_name': 'first',
        'custnmbr': 'first',
        'display_loc': lambda x: sorted(list(set(x))),
        'norm_loc': lambda x: list(set(x))
    }).reset_index()

    # Merge on normalized names
    merged = pd.merge(d1_grouped, d2_grouped, on='clean_name', how='left', suffixes=('_d1', '_d2'))

    # Determine overlapping locations
    def find_overlap(row):
        if pd.isna(row['custname_d2']): return []
        d1_norms, d1_origs = row['norm_loc_d1'], row['display_loc_d1']
        d2_norms = set(row['norm_loc_d2'])
        return [d1_origs[i] for i, n in enumerate(d1_norms) if n in d2_norms]

    merged['overlapping_locations'] = merged.apply(find_overlap, axis=1)
    return merged, d1_grouped, d2_grouped