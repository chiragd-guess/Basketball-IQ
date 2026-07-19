import requests
import pandas as pd
from bs4 import BeautifulSoup, Comment

# ======================
# Date Settings
# ======================
month = 2
day = 11
year = 2026

formatted_date = f"{month:02d}/{day:02d}"

url = f"https://www.sports-reference.com/cbb/boxscores/index.cgi?month={month}&day={day}&year={year}"

headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# ======================
# Extract Games
# ======================
games = soup.find_all("div", class_="game_summary")

# If games are hidden in comments
if not games:
    comments = soup.find_all(string=lambda text: isinstance(text, Comment))
    for comment in comments:
        if "game_summary" in comment:
            comment_soup = BeautifulSoup(comment, "html.parser")
            games = comment_soup.find_all("div", class_="game_summary")
            break

data = []

# ======================
# Process Each Game
# ======================
for game in games:
    rows = game.find_all("tr")

    if len(rows) < 2:
        continue

    try:
        team1 = rows[0].find("a").text.strip()
        score1_cell = rows[0].find("td", class_="right")

        team2 = rows[1].find("a").text.strip()
        score2_cell = rows[1].find("td", class_="right")

        # Skip if score cells missing
        if not score1_cell or not score2_cell:
            continue

        score1_text = score1_cell.text.strip()
        score2_text = score2_cell.text.strip()

        # Skip games without scores (future games)
        if not score1_text.isdigit() or not score2_text.isdigit():
            continue

        score1 = int(score1_text)
        score2 = int(score2_text)

        winner = team1 if score1 > score2 else team2

        data.append([
            formatted_date,
            team1,
            score1,
            team2,
            score2,
            winner
        ])

    except Exception as e:
        print("Skipping game due to error:", e)
        continue

# ======================
# Create DataFrame
# ======================
df = pd.DataFrame(data, columns=[
    "Date",
    "Away Team",
    "Away Score",
    "Home Team",
    "Home Score",
    "Winner"
])

# ======================
# Save File
# ======================
output_path = "/Users/macair45/Documents/Basketball_project/cbb_results_fixed_date.csv"
df.to_csv(output_path, index=False)

print(f"Saved {len(df)} games for {formatted_date} successfully.")
