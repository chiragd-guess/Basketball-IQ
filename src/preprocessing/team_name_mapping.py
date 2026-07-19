import pandas as pd

# -----------------------------
# 1. Paths
# -----------------------------
odd_path = "/Users/macair45/Documents/Basketball_project/csv_data/ncaab_odds_clean.csv"
kenpom_path = "/Users/macair45/Documents/Basketball_project/csv_data/kenpon_team_stat.csv"
mapping_path = "/Users/macair45/Documents/Basketball_project/csv_data/team_mapping_final.csv"
output_path = "/Users/macair45/Documents/Basketball_project/csv_data/final_merged_ncaab.csv"

# -----------------------------
# 2. Load data
# -----------------------------
odds = pd.read_csv(odd_path)
kenpom = pd.read_csv(kenpom_path)
team_map = pd.read_csv(mapping_path)

# -----------------------------
# 3. Clean mapping table
# -----------------------------
team_map = team_map.apply(lambda col: col.str.strip() if col.dtype == "object" else col)

# Create mapping dicts
odd_to_std = dict(zip(team_map["Odd API Name"], team_map["Standard Name"]))
kenpom_to_std = dict(zip(team_map["KenPom Name"], team_map["Standard Name"]))

# -----------------------------
# 4. Map original names to KenPom standard names
# -----------------------------
# Replace home and away names with KenPom standard names directly
odds["home_team"] = odds["home_team"].map(lambda x: team_map.loc[team_map["Odd API Name"] == x, "KenPom Name"].values[0] 
                                         if x in team_map["Odd API Name"].values else x)
odds["away_team"] = odds["away_team"].map(lambda x: team_map.loc[team_map["Odd API Name"] == x, "KenPom Name"].values[0] 
                                         if x in team_map["Odd API Name"].values else x)

# -----------------------------
# 5. Flag unmatched teams
# -----------------------------
odds["home_team_matched"] = odds["home_team"].isin(team_map["KenPom Name"])
odds["away_team_matched"] = odds["away_team"].isin(team_map["KenPom Name"])

# -----------------------------
# 6. Prepare KenPom stats
# -----------------------------
# Create home/away stats
home_stats = kenpom.set_index("Team").add_prefix("home_").reset_index().rename(columns={"Team": "home_team"})
away_stats = kenpom.set_index("Team").add_prefix("away_").reset_index().rename(columns={"Team": "away_team"})

# -----------------------------
# 7. Merge odds with KenPom stats
# -----------------------------
merged = odds.merge(home_stats, on="home_team", how="left")
merged = merged.merge(away_stats, on="away_team", how="left")

# -----------------------------
# 8. Cleanup
# -----------------------------
# Drop duplicate games based on EST time
merged = merged.drop_duplicates(subset=["home_team", "away_team", "game_time_est"])

# -----------------------------
# 9. Save final dataset
# -----------------------------
merged.to_csv(output_path, index=False, encoding="utf-8")
print("✅ Final merged CSV saved successfully")
print("Shape:", merged.shape)
print(merged.head(8))
print("Columns:")
print(merged.columns)

# -----------------------------
# 10. Optional: Export unmatched teams
# -----------------------------
unmatched = merged[(~merged["home_team_matched"]) | (~merged["away_team_matched"])]
unmatched = unmatched[["home_team", "away_team"]].drop_duplicates()

if not unmatched.empty:
    unmatched.to_csv(
        "/Users/macair45/Documents/Basketball_project/csv_data/unmatched_teams.csv",
        index=False,
        encoding="utf-8"
    )
    print(f"⚠️ {len(unmatched)} unmatched teams exported for manual mapping")
