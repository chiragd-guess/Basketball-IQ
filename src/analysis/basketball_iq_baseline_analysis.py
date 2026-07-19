import pandas as pd
import numpy as np
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep

# ---------------------------
# Load Data (2nd sheet)
# ---------------------------
file_path = "/Users/macair45/Documents/Analyzation/Basketball IQ Database (02_08).xlsx"
df = pd.read_excel(file_path, sheet_name=1)

# ---------------------------
# Filter to completed games with Kalshi probabilities
# ---------------------------
required_cols = [
    'Winner',
    'Predicted Winner',
    'Confidence (Winner)',
    'Home Team Win % Kalshi'

]

df = df.dropna(subset=required_cols).copy()
print(f"Total completed games with Kalshi data: {len(df)}")

# ---------------------------
# Create Actual Binary Outcome (1 = Home Win, 0 = Away Win)
# ---------------------------
df['Actual'] = np.where(df['Winner'] == df['Predicted Winner'], 1, 0)
print(df['Actual'].value_counts(normalize=True)*100)
print(df['Actual'].value_counts(normalize=False))