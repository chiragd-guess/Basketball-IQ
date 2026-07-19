from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import pandas as pd
import time
import re

# Setup Chrome
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")

driver = webdriver.Chrome(options=chrome_options)

url = "https://www.espn.com/mens-college-basketball/bpi/predictions/_/date/20260130"
driver.get(url)
time.sleep(5)  # wait for JS

table = driver.find_element(By.CSS_SELECTOR, "table.Table")
rows = table.find_elements(By.TAG_NAME, "tr")

matchups = []
i = 0
while i < len(rows)-1:
    row1 = rows[i].find_elements(By.TAG_NAME, "td")
    row2 = rows[i+1].find_elements(By.TAG_NAME, "td")
    
    if len(row1) >= 2 and len(row2) >= 1:
        team1 = row1[1].text.strip() if row1[1].text.strip() != "" else "--"
        team2 = row2[0].text.strip() if row2[0].text.strip() != "" else "--"
        
        # Matchup quality from first row
        match_quality = row1[3].text.strip() if len(row1) > 3 and row1[3].text.strip() != "" else "--"
        
        # Predicted Point Diff: first row
        pred_pt_diff1 = row1[4].text.strip() if len(row1) > 4 and row1[4].text.strip() != "" else "--"
        # Predicted Point Diff: scan second row for numeric if missing
        pred_pt_diff2 = "--"
        for col in row2:
            text = col.text.strip()
            if text != "" and re.match(r"^-?\d+(\.\d+)?$", text):
                pred_pt_diff2 = text
                break
        
        # Win probabilities
        win_prob1 = row1[5].text.strip() if len(row1) > 5 and row1[5].text.strip() != "" else "--"
        win_prob2 = "--"
        for col in row2:
            text = col.text.strip()
            if "%" in text:
                win_prob2 = text
                break

        matchups.append([team1, team2, match_quality, pred_pt_diff1, pred_pt_diff2, win_prob1, win_prob2])
        i += 2
    else:
        i += 1

driver.quit()

# Clean DataFrame
df = pd.DataFrame(matchups, columns=[
    "Team 1", "Team 2", "Matchup Quality",
    "Predicted Pt Diff Team 1", "Predicted Pt Diff Team 2",
    "Win Probability Team 1", "Win Probability Team 2"
])

df.to_csv("bpi_clean_final.csv", index=False)
print("Clean CSV saved with", len(df), "matchups")
