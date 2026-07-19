import pandas as pd
# Load merged dataset
path = "/Users/macair45/Documents/Basketball_project/csv_data/final_merged_ncaab.csv"
df = pd.read_csv(path)

# Full renaming mapping (only the ones we want to look KenPom-style)
rename_mapping = {
    "home_AdjEM": "home_netrtg",
    "home_AdjO": "home_ortg",
    "home_AdjO_Rank": "home_ortg_rank",
    "home_AdjD": "home_drtg",
    "home_AdjD_Rank": "home_drtg_rank",
    "home_AdjT": "home_adj_t",
    "home_AdjT_Rank": "home_adj_t_rank",
    "home_Luck": "home_luck",
    "home_Luck_Rank": "home_luck_rank",
    "home_SOS_AdjEM": "home_sos_netrtg",
    "home_SOS_AdjEM_Rank": "home_sos_netrtg_rank",
    "home_SOS_AdjO": "home_sos_ortg",
    "home_SOS_AdjO_Rank": "home_sos_ortg_rank",
    "home_SOS_AdjD": "home_sos_drtg",
    "home_SOS_AdjD_Rank": "home_sos_drtg_rank",
    "away_AdjEM": "away_netrtg",
    "away_AdjO": "away_ortg",
    "away_AdjO_Rank": "away_ortg_rank",
    "away_AdjD": "away_drtg",
    "away_AdjD_Rank": "away_drtg_rank",
    "away_AdjT": "away_adj_t",
    "away_AdjT_Rank": "away_adj_t_rank",
    "away_Luck": "away_luck",
    "away_Luck_Rank": "away_luck_rank",
    "away_SOS_AdjEM": "away_sos_netrtg",
    "away_SOS_AdjEM_Rank": "away_sos_netrtg_rank",
    "away_SOS_AdjO": "away_sos_ortg",
    "away_SOS_AdjO_Rank": "away_sos_ortg_rank",
    "away_SOS_AdjD": "away_sos_drtg",
    "away_SOS_AdjD_Rank": "away_sos_drtg_rank"
}

df = df.rename(columns=rename_mapping)

# Save cleaned dataset
df.to_csv(path, index=False, encoding="utf-8")

print("✅ Columns renamed to KenPom style while keeping all others intact.")
print(df.columns)