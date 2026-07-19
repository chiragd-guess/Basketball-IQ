import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency
import statsmodels.api as sm

# ================================
# LOAD DATA
# ================================
file_path = "/Users/macair45/Documents/Analyzation/Basketball IQ Database (02_08).xlsx"
df = pd.read_excel(file_path, sheet_name=1)

# ================================
# ------------------ BBIQ ANALYSIS ------------------
# ================================
# Keep only completed games
df_bbiq = df[df["Winner"].notna()].copy()

# Overall predicted probability of predicted winner
df_bbiq["Predicted_Prob"] = np.where(
    df_bbiq["Predicted Winner"] == df_bbiq["Home Team"],
    df_bbiq["Win Prob (Home)"],
    1 - df_bbiq["Win Prob (Home)"]
)

# 60% confidence threshold
df_bbiq["Conf_60+"] = (df_bbiq["Predicted_Prob"] >= 0.6).astype(int)

# Correctness relative to actual winner
df_bbiq["Correct"] = (df_bbiq["Predicted Winner"] == df_bbiq["Winner"]).astype(int)

# Contingency table
table_bbiq = pd.crosstab(df_bbiq["Conf_60+"], df_bbiq["Correct"])
print("\n=== BBIQ Contingency Table (<60% vs ≥60% confidence) ===")
print(table_bbiq)

# Chi-square test
chi2, p_value, dof, expected = chi2_contingency(table_bbiq)
print("\nBBIQ Chi-square test:")
print("Chi2 statistic:", chi2)
print("p-value:", p_value)

# Safe calculation of accuracy and CI
low_correct = table_bbiq.loc[0, 1] if 0 in table_bbiq.index else 0
low_total = table_bbiq.loc[0].sum() if 0 in table_bbiq.index else 0
high_correct = table_bbiq.loc[1, 1] if 1 in table_bbiq.index else 0
high_total = table_bbiq.loc[1].sum() if 1 in table_bbiq.index else 0

low_acc = (low_correct / low_total) if low_total > 0 else np.nan
high_acc = (high_correct / high_total) if high_total > 0 else np.nan

ci_low = sm.stats.proportion_confint(low_correct, low_total, alpha=0.05, method='wilson') if low_total > 0 else (np.nan, np.nan)
ci_high = sm.stats.proportion_confint(high_correct, high_total, alpha=0.05, method='wilson') if high_total > 0 else (np.nan, np.nan)

print("\nBBIQ <60% group accuracy:", "{:.2f}%".format(low_acc*100) if not np.isnan(low_acc) else "N/A")
print("BBIQ <60% 95% CI:", tuple(round(x*100, 2) for x in ci_low) if not np.isnan(ci_low[0]) else "N/A")
print("BBIQ ≥60% group accuracy:", "{:.2f}%".format(high_acc*100) if not np.isnan(high_acc) else "N/A")
print("BBIQ ≥60% 95% CI:", tuple(round(x*100, 2) for x in ci_high) if not np.isnan(ci_high[0]) else "N/A")

effect_size = (high_acc - low_acc) if not np.isnan(low_acc) else np.nan
print("\nBBIQ Effect size (≥60% - <60%):", "{:.2f}%".format(effect_size*100) if not np.isnan(effect_size) else "N/A")

# Bonferroni correction
n_tests = 1
p_adjusted = min(p_value * n_tests, 1.0)
print("BBIQ Adjusted p-value (Bonferroni):", p_adjusted)
print("BBIQ Result:", "Statistically significant" if p_adjusted < 0.05 else "Not statistically significant")

# ================================
# ------------------ KALSHI ANALYSIS ------------------
# ================================
# Filter Kalshi rows with all needed values
df_kalshi = df.dropna(subset=['Home Team Win % Kalshi', 'Away Team Win % Kalshi', 'Winner Kalshi', 'Winner']).copy()

# Normalize win % to 0-1
df_kalshi['Home Team Win % Kalshi'] = df_kalshi['Home Team Win % Kalshi'] / 100
df_kalshi['Away Team Win % Kalshi'] = df_kalshi['Away Team Win % Kalshi'] / 100

# Overall predicted probability of predicted winner
df_kalshi["Predicted_Prob"] = np.where(
    df_kalshi["Winner Kalshi"] == df_kalshi["Home Team"],
    df_kalshi["Home Team Win % Kalshi"],
    df_kalshi["Away Team Win % Kalshi"]
)

# 60% confidence threshold
df_kalshi["Conf_60+"] = (df_kalshi["Predicted_Prob"] >= 0.6).astype(int)

# Correctness relative to actual winner
df_kalshi["Correct"] = (df_kalshi["Winner Kalshi"] == df_kalshi["Winner"]).astype(int)

# Contingency table
table_kalshi = pd.crosstab(df_kalshi["Conf_60+"], df_kalshi["Correct"])
print("\n=== Kalshi Contingency Table (<60% vs ≥60% confidence) ===")
print(table_kalshi)

# Chi-square test
chi2, p_value, dof, expected = chi2_contingency(table_kalshi)
print("\nKalshi Chi-square test:")
print("Chi2 statistic:", chi2)
print("p-value:", p_value)

# Safe calculation of accuracy and CI
low_correct = table_kalshi.loc[0, 1] if 0 in table_kalshi.index else 0
low_total = table_kalshi.loc[0].sum() if 0 in table_kalshi.index else 0
high_correct = table_kalshi.loc[1, 1] if 1 in table_kalshi.index else 0
high_total = table_kalshi.loc[1].sum() if 1 in table_kalshi.index else 0

low_acc = (low_correct / low_total) if low_total > 0 else np.nan
high_acc = (high_correct / high_total) if high_total > 0 else np.nan

ci_low = sm.stats.proportion_confint(low_correct, low_total, alpha=0.05, method='wilson') if low_total > 0 else (np.nan, np.nan)
ci_high = sm.stats.proportion_confint(high_correct, high_total, alpha=0.05, method='wilson') if high_total > 0 else (np.nan, np.nan)

print("\nKalshi <60% group accuracy:", "{:.2f}%".format(low_acc*100) if not np.isnan(low_acc) else "N/A")
print("Kalshi <60% 95% CI:", tuple(round(x*100, 2) for x in ci_low) if not np.isnan(ci_low[0]) else "N/A")
print("Kalshi ≥60% group accuracy:", "{:.2f}%".format(high_acc*100) if not np.isnan(high_acc) else "N/A")
print("Kalshi ≥60% 95% CI:", tuple(round(x*100, 2) for x in ci_high) if not np.isnan(ci_high[0]) else "N/A")

effect_size = (high_acc - low_acc) if not np.isnan(low_acc) else np.nan
print("\nKalshi Effect size (≥60% - <60%):", "{:.2f}%".format(effect_size*100) if not np.isnan(effect_size) else "N/A")

# Bonferroni correction
p_adjusted = min(p_value * n_tests, 1.0)
print("Kalshi Adjusted p-value (Bonferroni):", p_adjusted)
print("Kalshi Result:", "Statistically significant" if p_adjusted < 0.05 else "Not statistically significant")
