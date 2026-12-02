print("test")
"""
How does diversification affect portfolio returns?
Dataset: risk_returns_clean.csv  (annualized returns of Stocks, Bonds,
60/40 Portfolio and Diversified Portfolio during 8 U.S. recessions)

"Time frames" = the 8 recession periods in the data.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

CSV_PATH = "data/processed/risk_returns_clean.csv"
OUT_DIR = "."

TYPES = ["Stocks", "Bonds", "60/40 Portfolio", "Diversified Portfolio"]
PORTFOLIOS = ["60/40 Portfolio", "Diversified Portfolio"]
COLORS = {"Stocks": "#d62728", "Bonds": "#7f7f7f",
          "60/40 Portfolio": "#1f77b4", "Diversified Portfolio": "#2ca02c"}

# ------------------------------------------------------------------ load
df = pd.read_csv(CSV_PATH)

# Order recession periods chronologically (by the order of their start year)
df["start_year"] = df["recession_period"].str.extract(r"(\d{4})").astype(int)
period_order = (df.drop_duplicates("recession_period")
                  .sort_values("start_year")["recession_period"].tolist())

# Wide table: rows = recession period, columns = investment type
ret = (df.pivot(index="recession_period", columns="investment_type",
                values="annualized_return")
         .loc[period_order, TYPES])

print("=" * 70)
print("ANNUALIZED RETURNS (%) BY RECESSION PERIOD")
print("=" * 70)
print(ret.round(2).to_string())
print("\nMissing values:", ret.isna().sum()[ret.isna().sum() > 0].to_dict())

# ------------------------------------------------------------------ 2. average returns
# (a) every period available for that investment type
avg_all = ret.mean()
# (b) like-for-like: only periods where ALL four types have data
common = ret.dropna()
avg_common = common.mean()
# (c) only periods when stocks lost money (the "bad times")
stock_loss_periods = ret.index[ret["Stocks"] < 0]
avg_stock_loss = ret.loc[stock_loss_periods].mean()
# (d) only periods when stocks gained
avg_stock_gain = ret.loc[ret["Stocks"] >= 0].mean()

avg_table = pd.DataFrame({
    "All available periods": avg_all,
    f"Common periods only (n={len(common)})": avg_common,
    f"Stocks-down periods (n={len(stock_loss_periods)})": avg_stock_loss,
    f"Stocks-up periods (n={(ret['Stocks'] >= 0).sum()})": avg_stock_gain,
})
print("\n" + "=" * 70)
print("AVERAGE ANNUALIZED RETURN (%)")
print("=" * 70)
print(avg_table.round(2).to_string())

# ------------------------------------------------------------------ 3. worst returns
worst = pd.DataFrame({
    "worst_return": ret.min(),
    "period": ret.idxmin(),
})
print("\n" + "=" * 70)
print("WORST RETURN BY INVESTMENT TYPE")
print("=" * 70)
print(worst.to_string())

# Worst return within each period (which type did worst / best)
print("\nWorst / best performer in each period:")
per = pd.DataFrame({"worst": ret.idxmin(axis=1), "best": ret.idxmax(axis=1)})
print(per.to_string())

# ------------------------------------------------------------------ 4. frequency of negative returns
neg_count = (ret < 0).sum()
n_obs = ret.notna().sum()
neg_freq = pd.DataFrame({
    "negative_periods": neg_count,
    "periods_with_data": n_obs,
    "pct_negative": (neg_count / n_obs * 100).round(1),
})
print("\n" + "=" * 70)
print("FREQUENCY OF NEGATIVE RETURNS")
print("=" * 70)
print(neg_freq.to_string())

# ------------------------------------------------------------------ 5. portfolio losses vs stock losses
# Only look at periods where stocks lost money and the portfolio has data
rows = []
for p in PORTFOLIOS:
    sub = ret.loc[ret["Stocks"] < 0, ["Stocks", p]].dropna()
    sub = sub.assign(
        portfolio=p,
        loss_avoided_pts=sub[p] - sub["Stocks"],                  # + = smaller loss
        pct_of_stock_loss=(sub[p] / sub["Stocks"] * 100).round(1),  # <100 = lost less
    )
    rows.append(sub.reset_index().rename(columns={p: "portfolio_return",
                                                  "Stocks": "stock_return"}))
loss_cmp = pd.concat(rows)[["recession_period", "portfolio", "stock_return",
                            "portfolio_return", "loss_avoided_pts",
                            "pct_of_stock_loss"]]
print("\n" + "=" * 70)
print("PORTFOLIO vs. STOCK LOSSES (periods where stocks were negative)")
print("=" * 70)
print(loss_cmp.round(2).to_string(index=False))

summary = (loss_cmp.groupby("portfolio")
           .agg(periods=("stock_return", "size"),
                avg_stock_loss=("stock_return", "mean"),
                avg_portfolio_return=("portfolio_return", "mean"),
                avg_loss_avoided_pts=("loss_avoided_pts", "mean"),
                periods_portfolio_beat_stocks=("loss_avoided_pts",
                                               lambda s: int((s > 0).sum()))))
print("\nSummary:")
print(summary.round(2).to_string())

# The trade-off: when stocks gain, how much upside do portfolios give up?
up = ret.loc[ret["Stocks"] >= 0]
print("\nUpside check - periods when stocks gained (avg return, %):")
print(up[["Stocks"] + PORTFOLIOS].mean().round(2).to_string())

# ------------------------------------------------------------------ 6. grouped bar: portfolio returns by period
short = {p: p.replace(" to ", "–\n") for p in period_order}
x = np.arange(len(period_order))
series = ["Stocks", "60/40 Portfolio", "Diversified Portfolio"]
w = 0.26

fig, ax = plt.subplots(figsize=(13, 6))
for i, s in enumerate(series):
    vals = ret[s].values
    bars = ax.bar(x + (i - 1) * w, np.nan_to_num(vals), w, label=s,
                  color=COLORS[s])
    for b, v in zip(bars, vals):
        if np.isnan(v):                      # mark missing data
            ax.text(b.get_x() + b.get_width() / 2, 0.5, "n/a", ha="center",
                    va="bottom", fontsize=7, color="gray", rotation=90)
ax.axhline(0, color="black", lw=0.8)
ax.set_xticks(x)
ax.set_xticklabels([short[p] for p in period_order], fontsize=8)
ax.set_ylabel("Annualized return (%)")
ax.set_title("Portfolio vs. Stock Returns During Each Recession")
ax.legend()
ax.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/portfolio_returns_by_period.png", dpi=150)
plt.close()

# ------------------------------------------------------------------ 7. grouped bar: average returns
# Groups = investment type; bars = all periods vs. stocks-down vs. stocks-up
cols = list(avg_table.columns)
cols_plot = [cols[0], cols[2], cols[3]]
bar_colors = ["#4c72b0", "#c44e52", "#55a868"]
x = np.arange(len(TYPES))
w = 0.26

fig, ax = plt.subplots(figsize=(11, 6))
for i, (c, col) in enumerate(zip(cols_plot, bar_colors)):
    vals = avg_table.loc[TYPES, c].values
    bars = ax.bar(x + (i - 1) * w, vals, w, label=c, color=col)
    ax.bar_label(bars, fmt="%.1f", fontsize=8, padding=2)
ax.axhline(0, color="black", lw=0.8)
ax.set_xticks(x)
ax.set_xticklabels(TYPES)
ax.set_ylabel("Average annualized return (%)")
ax.set_title("Average Returns by Investment Type")
ax.legend()
ax.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/average_returns_grouped.png", dpi=150)
plt.close()

print(f"\nCharts saved to {OUT_DIR}")
