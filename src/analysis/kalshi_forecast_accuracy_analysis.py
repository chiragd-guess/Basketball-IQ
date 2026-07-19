import pandas as pd
import numpy as np
import statsmodels.api as sm
from scipy.stats import chi2_contingency

# Load data
file_path = "/Users/macair45/Documents/Analyzation/Basketball IQ Database (02_08).xlsx"
df = pd.read_excel(file_path, sheet_name=1)

# ------------------ KALSHI ANALYSIS ------------------
# Keep rows with required columns
df_kalshi = df.dropna(subset=['Home Team Win % Kalshi', 'Away Team Win % Kalshi', 'Winner']).copy()

# Normalize percentages to 0-1
df_kalshi['Home Team Win % Kalshi'] /= 100
df_kalshi['Away Team Win % Kalshi'] /= 100

# Step 1: Determine which team has higher probability
df_kalshi['Predicted Winner'] = np.where(
    df_kalshi['Home Team Win % Kalshi'] >= df_kalshi['Away Team Win % Kalshi'],
    df_kalshi['Home Team'],
    df_kalshi['Away Team']
)

# Step 2: Overall accuracy without threshold
df_kalshi['Correct'] = (df_kalshi['Predicted Winner'] == df_kalshi['Winner']).astype(int)
overall_acc = df_kalshi['Correct'].mean()
print("Kalshi overall accuracy (no threshold): {:.2f}%".format(overall_acc * 100))
print(df_kalshi['Correct'].value_counts())
# Step 3: Probability of predicted winner
df_kalshi['Predicted Prob'] = np.where(
    df_kalshi['Predicted Winner'] == df_kalshi['Home Team'],
    df_kalshi['Home Team Win % Kalshi'],
    df_kalshi['Away Team Win % Kalshi']
)

# Step 4: Apply 60% threshold
df_kalshi['Conf_60+'] = (df_kalshi['Predicted Prob'] >= 0.6).astype(int)

# Step 5: Contingency table
table_kalshi = pd.crosstab(df_kalshi['Conf_60+'], df_kalshi['Correct'])
print("\nKalshi Contingency Table (<60% vs ≥60% confidence):")
print(table_kalshi)

# Step 6: Accuracy and CI per group
low_correct = table_kalshi.loc[0,1] if 0 in table_kalshi.index else 0
low_total = table_kalshi.loc[0].sum() if 0 in table_kalshi.index else 0
high_correct = table_kalshi.loc[1,1] if 1 in table_kalshi.index else 0
high_total = table_kalshi.loc[1].sum() if 1 in table_kalshi.index else 0

low_acc = low_correct / low_total if low_total > 0 else np.nan
high_acc = high_correct / high_total if high_total > 0 else np.nan

ci_low = sm.stats.proportion_confint(low_correct, low_total, alpha=0.05, method='wilson') if low_total > 0 else (np.nan, np.nan)
ci_high = sm.stats.proportion_confint(high_correct, high_total, alpha=0.05, method='wilson') if high_total > 0 else (np.nan, np.nan)

print("\n<60% group accuracy: {:.2f}%".format(low_acc*100))
print("95% CI:", tuple(round(x*100,2) for x in ci_low))
print("≥60% group accuracy: {:.2f}%".format(high_acc*100))
print("95% CI:", tuple(round(x*100,2) for x in ci_high))

# Step 7: Chi-square test
chi2, p_value, dof, expected = chi2_contingency(table_kalshi)
effect_size = high_acc - low_acc

print("\nEffect size (≥60% - <60%): {:.2f}%".format(effect_size*100))
print("Chi-square statistic:", chi2)
print("p-value:", p_value)
