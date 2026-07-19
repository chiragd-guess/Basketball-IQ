import requests
from bs4 import BeautifulSoup
import pandas as pd

# -----------------------------
# 1. Fetch page
# -----------------------------
url = "https://kenpom.com/"
session = requests.Session()
response = session.get(url)

soup = BeautifulSoup(response.content, "html.parser")

# -----------------------------
# 2. Locate ratings table
# -----------------------------
table = soup.find("table")

# Read table into pandas
df_raw = pd.read_html(str(table))[0]

# -----------------------------
# 3. Remove multi-row junk headers
# -----------------------------
# Keep only rows where Rank is numeric
df_raw = df_raw[df_raw.iloc[:, 0].astype(str).str.isnumeric()]

# Reset index
df_raw.reset_index(drop=True, inplace=True)

# -----------------------------
# 4. Clean column names
# -----------------------------
df_raw.columns = [
    "Rank", "Team", "Conf", "W-L",
    "AdjEM", "AdjO", "AdjO_Rank",
    "AdjD", "AdjD_Rank",
    "AdjT", "AdjT_Rank",
    "Luck", "Luck_Rank",
    "SOS_AdjEM", "SOS_AdjEM_Rank",
    "SOS_AdjO", "SOS_AdjO_Rank",
    "SOS_AdjD", "SOS_AdjD_Rank",
    "NCSOS", "NCSOS_Rank"
]

# -----------------------------
# 5. Split W-L into Wins & Losses
# -----------------------------
df_raw[["Wins", "Losses"]] = (
    df_raw["W-L"]
    .str.strip()
    .str.split("-", expand=True)
)

# Convert Wins/Losses to integers
df_raw["Wins"] = df_raw["Wins"].astype(int)
df_raw["Losses"] = df_raw["Losses"].astype(int)

# Drop original W-L column
df_raw.drop(columns=["W-L"], inplace=True)



# -----------------------------
# 7. Save clean CSV
# -----------------------------
df_raw.to_csv(
    "/Users/macair45/Documents/Basketball_project/csv_data/kenpon_team_stat.csv",
    index=False,
    encoding="utf-8"
)


print("✅ KenPom dataset saved with Wins/Losses split cleanly")
print(df_raw.head())
