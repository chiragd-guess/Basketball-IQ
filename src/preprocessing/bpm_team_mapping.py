import pandas as pd

# Load your scraped CSV
scraped_csv_path = "/Users/macair45/Documents/BPM/bpi_clean_final.csv"
df = pd.read_csv(scraped_csv_path)

# Load team mapping CSV
mapping_path = "/Users/macair45/Documents/Basketball_project/csv_data/team_mapping_final.csv"
mapping_df = pd.read_csv(mapping_path)

# Create a dictionary for KenPom Name -> Standard Name
kenpom_to_standard = dict(zip(mapping_df["KenPom Name"], mapping_df["Standard Name"]))

# Replace team names
df["Team 1"] = df["Team 1"].map(kenpom_to_standard).fillna(df["Team 1"])
df["Team 2"] = df["Team 2"].map(kenpom_to_standard).fillna(df["Team 2"])

# Save new CSV
df.to_csv("bpi_clean_final_standard.csv", index=False)
print("KenPom names converted to Standard names and CSV saved!")
