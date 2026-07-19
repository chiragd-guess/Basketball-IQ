import pandas as pd

# -----------------------------
# 1. Load master stats and BPI
# -----------------------------
master_path = "/Users/macair45/Documents/Basketball_project/csv_data/final_master_stats.csv"
df_master = pd.read_csv(master_path)

bpi_path = "bpi_clean_final.csv"
bpi_df = pd.read_csv(bpi_path)

# -----------------------------
# 2. Normalize team names
# -----------------------------
df_master['home_team_norm'] = df_master['home_team'].str.strip().str.lower()
df_master['away_team_norm'] = df_master['away_team'].str.strip().str.lower()

bpi_df['Team 1_norm'] = bpi_df['Team 1'].str.strip().str.lower()
bpi_df['Team 2_norm'] = bpi_df['Team 2'].str.strip().str.lower()

# -----------------------------
# 3. Merge BPI stats ignoring order
# -----------------------------
def merge_bpi_master(df_master, bpi_df):
    # Merge where home_team = Team 1 and away_team = Team 2
    merged1 = df_master.merge(
        bpi_df,
        left_on=['home_team_norm','away_team_norm'],
        right_on=['Team 1_norm','Team 2_norm'],
        how='left',
        suffixes=('','_bpi')
    )

    # Merge where home_team = Team 2 and away_team = Team 1 (swapped)
    merged2 = df_master.merge(
        bpi_df,
        left_on=['home_team_norm','away_team_norm'],
        right_on=['Team 2_norm','Team 1_norm'],
        how='left'
    )

    # Rename BPI columns in merged2 to avoid KeyError
    for col in ['Matchup Quality','Predicted Pt Diff Team 1','Predicted Pt Diff Team 2',
                'Win Probability Team 1','Win Probability Team 2']:
        if col in merged2.columns:
            merged2.rename(columns={col: col+'_bpi'}, inplace=True)

    # Combine merged1 + merged2 safely
    for col in ['Matchup Quality','Predicted Pt Diff Team 1','Predicted Pt Diff Team 2',
                'Win Probability Team 1','Win Probability Team 2']:
        col2 = col+'_bpi'
        if col2 in merged2.columns:
            merged1[col] = merged1[col].combine_first(merged2[col2])

    return merged1

df_master = merge_bpi_master(df_master, bpi_df)

# -----------------------------
# 4. Align BPI stats to home/away properly
# -----------------------------
def align_home(row):
    # Initialize
    row['Home_Predicted_Pt_Diff'] = ""
    row['Away_Predicted_Pt_Diff'] = ""
    row['Home_Win_Prob'] = ""
    row['Away_Win_Prob'] = ""

    # Check if Team 1 in BPI exists
    t1 = row.get('Team 1_norm', "")
    t2 = row.get('Team 2_norm', "")

    # Fill only if data exists
    if pd.notna(row.get('Predicted Pt Diff Team 1')) or pd.notna(row.get('Win Probability Team 1')):
        if t1 == row['home_team_norm']:
            row['Home_Predicted_Pt_Diff'] = row.get('Predicted Pt Diff Team 1', "")
            row['Away_Predicted_Pt_Diff'] = row.get('Predicted Pt Diff Team 2', "")
            row['Home_Win_Prob'] = row.get('Win Probability Team 1', "")
            row['Away_Win_Prob'] = row.get('Win Probability Team 2', "")
        else:
            row['Home_Predicted_Pt_Diff'] = row.get('Predicted Pt Diff Team 2', "")
            row['Away_Predicted_Pt_Diff'] = row.get('Predicted Pt Diff Team 1', "")
            row['Home_Win_Prob'] = row.get('Win Probability Team 2', "")
            row['Away_Win_Prob'] = row.get('Win Probability Team 1', "")

    return row

df_master = df_master.apply(align_home, axis=1)

# -----------------------------
# 5. Drop helper columns
# -----------------------------
df_master.drop(columns=['Team 1','Team 2','Team 1_norm','Team 2_norm',
                        'home_team_norm','away_team_norm',
                        'Predicted Pt Diff Team 1','Predicted Pt Diff Team 2',
                        'Win Probability Team 1','Win Probability Team 2'], inplace=True, errors='ignore')

# -----------------------------
# 6. Save final CSV
# -----------------------------
output_path = "/Users/macair45/Documents/BPM/final_master_stats_with_bpi.csv"
df_master.to_csv(output_path, index=False, encoding="utf-8")

print("✅ Final CSV saved — BPI stats merged and aligned properly to home/away with safe filling.")
print(df_master.head())
