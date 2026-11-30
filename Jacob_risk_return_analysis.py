

import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CSV_PATH = sys.argv[1] if len(sys.argv) > 1 else "risk_returns_clean.csv"
ORDER = ["Stocks", "60/40 Portfolio", "Diversified Portfolio", "Bonds"]

# --- Load: rows = investment types, columns = recessions ---------------------
df = pd.read_csv(CSV_PATH)
ret = df.pivot(index="investment_type", columns="recession_period", values="annualized_return")
sd = df.pivot(index="investment_type", columns="recession_period", values="standard_deviation")

# Keep only recessions where every investment has both a return and a risk figure,
# so the averages compare the same periods (this leaves 5 of the 8 recessions)

common = [p for p in ret.columns if ret[p].notna().all() and sd[p].notna().all()]
avg_ret = ret.loc[ORDER, common].mean(axis=1)
avg_sd = sd.loc[ORDER, common].mean(axis=1)
print(f"Averaged over {len(common)} recessions: {common}\n")
print(pd.DataFrame({"Avg return (%)": avg_ret, "Avg risk (%)": avg_sd}).round(2))

# --- Plot ---------------------------------------------------------------------
x = np.arange(len(ORDER))
width = 0.38

fig, ax = plt.subplots(figsize=(9, 6))
bars_ret = ax.bar(x - width / 2, avg_ret, width, label="Avg. return (%)", color="#2E86AB")
bars_sd = ax.bar(x + width / 2, avg_sd, width, label="Avg. risk: std dev (%)", color="#E6A23C")

ax.bar_label(bars_ret, fmt="%.1f", padding=3)  # number on top of each bar
ax.bar_label(bars_sd, fmt="%.1f", padding=3)
ax.axhline(0, color="black", linewidth=0.8)
ax.margins(y=0.12)

ax.set_xticks(x)
ax.set_xticklabels(ORDER)
ax.set_ylabel("Percent")
ax.set_title(f"Return and risk by portfolio ({len(common)} common recessions)",
             fontsize=13, fontweight="bold", loc="left")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)
ax.legend(frameon=False)

fig.tight_layout()
fig.savefig("risk_and_return_by_portfolio.png", dpi=200, bbox_inches="tight")
plt.show()
