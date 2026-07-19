from datetime import datetime
import requests
import pandas as pd

# -----------------------------
# 1. Set dates to fetch (ET)
# -----------------------------
dates_to_fetch = ["20260117", "20260118"]

all_games = []

# -----------------------------
# 2. Fetch scheduled games from ESPN
# -----------------------------
for espn_date in dates_to_fetch:
    url = (
        "http://site.api.espn.com/apis/site/v2/sports/"
        "basketball/mens-college-basketball/scoreboard"
        f"?dates={espn_date}"
    )

    response = requests.get(url)
    if response.status_code != 200:
        print(f"⚠️ Failed to fetch {espn_date}: {response.status_code}")
        continue

    data = response.json()

    for game in data.get("events", []):
        competition = game["competitions"][0]
        competitors = competition["competitors"]

        home = next(c for c in competitors if c["homeAway"] == "home")
        away = next(c for c in competitors if c["homeAway"] == "away")

        # Only upcoming or live games
        if game["status"]["type"]["state"] in ["pre", "in"]:
            all_games.append({
                "game_id": game["id"],
                "home_team": home["team"]["displayName"],
                "away_team": away["team"]["displayName"],
                "start_time": game["date"],
                "venue": competition["venue"]["fullName"],
                "status": game["status"]["type"]["name"]
            })

# -----------------------------
# 3. Save CSV
# -----------------------------
df_scheduled = pd.DataFrame(all_games)

output_path = (
    "/Users/macair45/Documents/Basketball_project/"
    "csv_data/espn_scheduled_17_18.csv"
)

df_scheduled.to_csv(output_path, index=False, encoding="utf-8")

print(f"✅ ESPN Scheduled Games Saved: {len(df_scheduled)} rows")
print(df_scheduled.head(8))
