from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import pandas as pd
import re

options = Options()
options.add_argument("--user-data-dir=/Users/macair45/selenium-profile")
options.add_argument("--start-maximized")
options.add_argument("--remote-debugging-port=9222")

driver = webdriver.Chrome(options=options)

driver.get("https://kalshi.com/sports/basketball/college-basketball-m")

print("Log in manually if needed...")
time.sleep(5)  # You have 5 seconds to log in manually

# Scroll fully
for _ in range(40):
    driver.execute_script("window.scrollBy(0, 2000);")
    time.sleep(1)

time.sleep(5)

body_text = driver.find_element(By.TAG_NAME, "body").text
driver.quit()

lines = body_text.split("\n")

matchups = []
i = 0

while i < len(lines) - 3:
    if re.match(r"\d+%", lines[i+2]) and re.match(r"\d+%", lines[i+3]):
        team1 = lines[i].strip()
        team2 = lines[i+1].strip()
        prob1 = lines[i+2].strip()
        prob2 = lines[i+3].strip()
        matchups.append([team1, prob1, team2, prob2])
        i += 4
    else:
        i += 1

df = pd.DataFrame(matchups, columns=["Team 1", "Team 1 Win %", "Team 2", "Team 2 Win %"])
df.to_csv("kalshi_game_winner.csv", index=False)

print("Saved", len(df), "matchups")
print(df.head())
