import pandas as pd

# -----------------------------
# 1. Load merged dataset
# -----------------------------
path = "/Users/macair45/Documents/Basketball_project/csv_data/final_merged_ncaab.csv"
df = pd.read_csv(path)

# -----------------------------
# 2. Create empty feature columns (spaces)
# -----------------------------
df['gap1'] = ""
df['gap2'] = ""
df['gap3'] = ""

# -----------------------------
# 3. Order moneylines, pick favorite spread & team
# -----------------------------
def process_favorite(row):
    try:
        home_ml = float(row.get("moneyline_home", 0))
    except:
        home_ml = 0
    try:
        away_ml = float(row.get("moneyline_away", 0))
    except:
        away_ml = 0

    # Order: smaller first = favorite
    moneyline_first, moneyline_second = sorted([home_ml, away_ml])

    # Favorite team
    if moneyline_first == home_ml:
        fav_team = row.get("home_team", "")
        vegas_spread = row.get("spread_home", "")
    else:
        fav_team = row.get("away_team", "")
        vegas_spread = row.get("spread_away", "")

    return pd.Series([moneyline_first, moneyline_second, vegas_spread, fav_team])

df[['moneyline_first', 'moneyline_second', 'vegas_spread', 'favorite_team']] = df.apply(process_favorite, axis=1)

# -----------------------------
# 4. Select final column order
# -----------------------------
final_columns = [
    "game_time_est",     # Date
    "gap1",
    "away_team",         # Away Team
    "home_team",         # Home Team
    "gap2",
    "away_netrtg",       # Away NetRating
    "home_netrtg",       # Home NetRating
    "gap3",
    "moneyline_first",   # Favorite ML
    "moneyline_second",  # Underdog ML
    "vegas_spread",      # Spread of favorite
    "favorite_team"      # Favorite team according to moneyline
]

# Ensure missing columns exist
for col in final_columns:
    if col not in df.columns:
        df[col] = ""

df_final = df[final_columns]

# -----------------------------
# 5. Save final master-ready CSV
# -----------------------------
output_path = "/Users/macair45/Documents/Basketball_project/csv_data/final_master_stats.csv"
df_final.to_csv(output_path, index=False, encoding="utf-8")

print("✅ Final master-ready CSV saved with favorite/underdog, favorite spread, and favorite team.")