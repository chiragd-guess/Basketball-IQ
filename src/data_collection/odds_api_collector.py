import requests
import pandas as pd
import re

# -----------------------------
# 1. API Setup
# -----------------------------
API_KEY = "ODDS_API_KEY"
URL = "https://api.the-odds-api.com/v4/sports/basketball_ncaab/odds/"

PARAMS = {
    "apiKey": API_KEY,
    "regions": "us",
    "markets": "h2h,spreads,totals",
    "oddsFormat": "american"
}

# -----------------------------
# 2. Request Data
# -----------------------------
response = requests.get(URL, params=PARAMS)

if response.status_code != 200:
    raise Exception(f"API request failed: {response.status_code} {response.text}")

data = response.json()

# -----------------------------
# 3. Helper: Normalise team names
# -----------------------------
def fix_team_name(name):
    if pd.isna(name):
        return name
    return re.sub(r'\bSt\.?\b', 'State', name)

# -----------------------------
# 4. Flatten API JSON
# -----------------------------
games = []

for game in data:
    game_time = game.get("commence_time")
    home_team = fix_team_name(game.get("home_team"))
    away_team = fix_team_name(game.get("away_team"))

    moneyline = {}
    spread = {}
    total_points = None

    for bookmaker in game.get("bookmakers", []):
        for market in bookmaker.get("markets", []):
            if market["key"] == "h2h":
                moneyline = {
                    outcome["name"]: outcome["price"]
                    for outcome in market["outcomes"]
                }
            elif market["key"] == "spreads":
                spread = {
                    outcome["name"]: outcome["point"]
                    for outcome in market["outcomes"]
                }
            elif market["key"] == "totals" and market["outcomes"]:
                total_points = market["outcomes"][0].get("total")

    games.append({
        "game_time_utc": game_time,
        "home_team": home_team,
        "away_team": away_team,
        "moneyline": moneyline,
        "spread": spread,
        "total_points": total_points
    })

df_odds = pd.DataFrame(games)

# -----------------------------
# 5. Timezone Handling (UTC → EST)
# -----------------------------
df_odds["game_time_utc"] = pd.to_datetime(df_odds["game_time_utc"], utc=True)
df_odds["game_time_est"] = df_odds["game_time_utc"].dt.tz_convert("America/New_York")

# Filter for Jan 23 (EST)
TARGET_DATE = "2026-02-11"

df_odds = df_odds[
    df_odds["game_time_est"].dt.strftime("%Y-%m-%d") == TARGET_DATE
]

# -----------------------------
# 6. Split Moneyline & Spread
# -----------------------------
df_odds["moneyline_home"] = df_odds.apply(
    lambda x: x["moneyline"].get(x["home_team"]) if isinstance(x["moneyline"], dict) else None,
    axis=1
)

df_odds["moneyline_away"] = df_odds.apply(
    lambda x: x["moneyline"].get(x["away_team"]) if isinstance(x["moneyline"], dict) else None,
    axis=1
)

df_odds["spread_home"] = df_odds.apply(
    lambda x: x["spread"].get(x["home_team"]) if isinstance(x["spread"], dict) else None,
    axis=1
)

df_odds["spread_away"] = df_odds.apply(
    lambda x: x["spread"].get(x["away_team"]) if isinstance(x["spread"], dict) else None,
    axis=1
)

# Drop raw dicts
df_odds.drop(columns=["moneyline", "spread"], inplace=True)

# -----------------------------
# 7. Save CSV
# -----------------------------
OUTPUT_PATH = "/Users/macair45/Documents/Basketball_project/csv_data/ncaab_odds_clean.csv"

df_odds.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")

print(f"✅ Odds data saved for {TARGET_DATE} (EST)")
print(df_odds.shape)
