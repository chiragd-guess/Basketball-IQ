import pandas as pd

# Paths
master_path = "/Users/macair45/Documents/Analyzation/Basketball IQ Database (02_08).xlsx"
scores_path = "/Users/macair45/Documents/Basketball_project/cbb_results_fixed_date.csv"
output_path = "/Users/macair45/Documents/Basketball_project/Basketball IQ Database Merged_0128.csv"

# Load master (main sheet) and scores
master_df = pd.read_excel(master_path, sheet_name=1)
scores_df = pd.read_csv(scores_path)

# Convert master Date to string MM/DD
master_df['Date_str'] = master_df['Date'].dt.strftime('%m/%d')
scores_df['Date_str'] = scores_df['Date']  # already like '01/28'

# Filter only 01/28
master_0128 = master_df[master_df['Date_str'] == '02/08'].copy()
scores_0128 = scores_df[scores_df['Date_str'] == '02/08'].copy()

# Merge on Date_str + Home Team + Away Team
merged_df = master_0128.merge(
    scores_0128[['Date_str', 'Home Team', 'Away Team', 'Home Score', 'Away Score', 'Winner']],
    how='left',
    on=['Date_str', 'Home Team', 'Away Team'],
    suffixes=('', '_Actual')
)

# Update master columns with actual scores if available
for col in ['Home Score', 'Away Score', 'Winner']:
    merged_df[col] = merged_df[col + '_Actual'].combine_first(merged_df[col])

# Drop temporary columns
merged_df.drop(columns=['Date_str', 'Home Score_Actual', 'Away Score_Actual', 'Winner_Actual'], inplace=True)

# Save final merged file
merged_df.to_csv(output_path, index=False)
print(merged_df.head(5))
print("01/28 merge complete. Saved to:", output_path)