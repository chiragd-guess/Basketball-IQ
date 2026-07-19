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
# FILTER KALSHI DATA (keep only rows where Kalshi values exist)
# ================================
df_kalshi = df.dropna(subset=['Home Team Win % Kalshi', 'Away Team Win % Kalshi', 'Winner Kalshi']).copy()

# ================================
# NORMALIZE WIN % TO 0-1
# ================================
df_kalshi['Home Team Win % Kalshi'] = df_kalshi['Home Team Win % Kalshi'] / 100
df_kalshi['Away Team Win % Kalshi'] = df_kalshi['Away Team Win % Kalshi'] / 100

# ================================
# KEEP ONLY COMPLETED GAMES
# ================================
df_kalshi = df_kalshi[df_kalshi["Winner Kalshi"].notna()].copy()

# ================================
# CREATE 60% CONFIDENCE THRESHOLD
# ================================
df_kalshi["Kalshi_60+"] = (df_kalshi["Home Team Win % Kalshi"] >= 0.6).astype(int)
df_kalshi["Kalshi_Correct"] = (df_kalshi["Winner Kalshi"] == df_kalshi["Home Team"]).astype(int)

# ================================
# BUILD CONTINGENCY TABLE
# ================================
table_60 = pd.crosstab(df_kalshi["Kalshi_60+"], df_kalshi["Kalshi_Correct"])
print("\nContingency Table (<60% vs ≥60% confidence) for Kalshi:")
print(table_60)

# ================================
# CHI-SQUARE TEST
# ================================
chi2, p_value, dof, expected = chi2_contingency(table_60)
print("\nChi-square test:")
print("Chi2 statistic:", chi2)
print("p-value:", p_value)

# ================================
# 95% CONFIDENCE INTERVALS (safe)
# ================================
low_correct = table_60.loc[0, 1] if 0 in table_60.index else 0
low_total = table_60.loc[0].sum() if 0 in table_60.index else 0

high_correct = table_60.loc[1, 1] if 1 in table_60.index else 0
high_total = table_60.loc[1].sum() if 1 in table_60.index else 0

low_acc = (low_correct / low_total) if low_total > 0 else np.nan
high_acc = (high_correct / high_total) if high_total > 0 else np.nan

ci_low = sm.stats.proportion_confint(low_correct, low_total, alpha=0.05, method='wilson') if low_total > 0 else (np.nan, np.nan)
ci_high = sm.stats.proportion_confint(high_correct, high_total, alpha=0.05, method='wilson') if high_total > 0 else (np.nan, np.nan)

print("\n<60% group accuracy: {:.2f}%".format(low_acc*100) if not np.isnan(low_acc) else "<60% group accuracy: N/A")
print("<60% 95% CI:", tuple(round(x*100, 2) for x in ci_low) if not np.isnan(ci_low[0]) else "N/A")

print("≥60% group accuracy: {:.2f}%".format(high_acc*100) if not np.isnan(high_acc) else "≥60% group accuracy: N/A")
print("≥60% 95% CI:", tuple(round(x*100, 2) for x in ci_high) if not np.isnan(ci_high[0]) else "N/A")

# ================================
# EFFECT SIZE
# ================================
effect_size = (high_acc - low_acc) if not np.isnan(low_acc) else np.nan
print("\nEffect size (≥60% - <60%): {:.2f}%".format(effect_size*100) if not np.isnan(effect_size) else "Effect size: N/A")

# ================================
# BONFERRONI CORRECTION
# ================================
n_tests = 1  # adjust if testing multiple thresholds
p_adjusted = min(p_value * n_tests, 1.0)
print("\nAdjusted p-value (Bonferroni):", p_adjusted)

# ================================
# SUMMARY
# ================================
if p_adjusted < 0.05:
    print("\nResult: Statistically significant difference between <60% and ≥60% confidence groups for Kalshi.")
else:
    print("\nResult: Not statistically significant for Kalshi.")
