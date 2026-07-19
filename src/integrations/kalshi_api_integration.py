import pandas as pd

# ---------------------------
# File paths
# ---------------------------
iq_file = "/Users/macair45/Documents/Analyzation/Basketball IQ Database (02_08).xlsx"
kalshi_file = "/Users/macair45/Documents/BPM/kalshi_game_winner.csv"
output_file = "/Users/macair45/Documents/Khalsi/master_games_02_05.csv"

# ---------------------------
# Clean helper
# ---------------------------
def clean_team(x):
    return str(x).lower().replace('.', '').replace('(', '').replace(')', '').strip()

def create_game_key(team1, team2):
    return '_'.join(sorted([team1, team2]))

# ---------------------------
# 1. Read IQ (MASTER FILE)
# ---------------------------
iq_df = pd.read_excel(iq_file, sheet_name=1)
iq_df.columns = iq_df.columns.str.strip()
iq_df['Date'] = pd.to_datetime(iq_df['Date']).dt.strftime('%m/%d')
iq_df['Away Team'] = iq_df['Away Team'].apply(clean_team)
iq_df['Home Team'] = iq_df['Home Team'].apply(clean_team)

# Create order-independent game key
iq_df['game_key'] = iq_df.apply(
    lambda r: create_game_key(r['Away Team'], r['Home Team']),
    axis=1
)

# ---------------------------
# 2. Read Kalshi
# ---------------------------
kalshi_df = pd.read_csv(kalshi_file)
kalshi_df.columns = kalshi_df.columns.str.strip()
kalshi_df['Date'] = kalshi_df['Date'].astype(str).str.strip()
kalshi_df['Team 1'] = kalshi_df['Team 1'].apply(clean_team)
kalshi_df['Team 2'] = kalshi_df['Team 2'].apply(clean_team)
kalshi_df['Team 1 Win %'] = kalshi_df['Team 1 Win %'].str.rstrip('%').astype(float)
kalshi_df['Team 2 Win %'] = kalshi_df['Team 2 Win %'].str.rstrip('%').astype(float)

# Create same game key
kalshi_df['game_key'] = kalshi_df.apply(
    lambda r: create_game_key(r['Team 1'], r['Team 2']),
    axis=1
)

# ---------------------------
# 3. Merge (MASTER ORDER PRESERVED)
# ---------------------------
merged = pd.merge(
    iq_df,
    kalshi_df[['Date', 'game_key', 'Team 1', 'Team 2', 'Team 1 Win %', 'Team 2 Win %']],
    on=['Date', 'game_key'],
    how='left'
)

# ---------------------------
# 4. Assign correct Away/Home Win %
# ---------------------------
def assign_win_pct(row):
    if pd.isna(row['Team 1']):
        return pd.Series([float('nan'), float('nan')])

    if row['Away Team'] == row['Team 1']:
        away = row['Team 1 Win %']
        home = row['Team 2 Win %']
    else:
        away = row['Team 2 Win %']
        home = row['Team 1 Win %']

    return pd.Series([away, home])

merged[['Away Team Win %', 'Home Team Win %']] = merged.apply(assign_win_pct, axis=1)

# ---------------------------
# 5. Final DataFrame (MASTER ORDER)
# ---------------------------
final_df = merged[['Date', 'Away Team', 'Home Team', 'Away Team Win %', 'Home Team Win %']].copy()

# Filter specific date
final_df = final_df[final_df['Date'] == '02/10']

# ---------------------------
# 6. Save CSV
# ---------------------------
final_df.to_csv(output_file, index=False)

# ---------------------------
# 7. Summary
# ---------------------------
print("Merge complete.")
print("Total IQ games:", len(final_df))
print("Matched games:", final_df['Away Team Win %'].notna().sum())
print("Unmatched games:", final_df['Away Team Win %'].isna().sum())
print("Saved to:", output_file)
