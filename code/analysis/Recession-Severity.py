import pandas as pd
import matplotlib.pyplot as plt

asset_data = pd.read_csv('data/processed/asset_returns_clean.csv')

print(asset_data.head())

plt.figure(figsize=(10, 6))

for category, group in asset_data.groupby('asset_category'):
    plt.scatter(
        group['gdp_decline'],
        group['asset_return'],
        label=category
    )

plt.axhline(0, color='black', linestyle='--')
plt.xlabel('GDP Decline (%)')
plt.ylabel('Asset Return (%)')
plt.title('Recession Severity vs. Asset Returns')
plt.legend()
plt.tight_layout()

# Classify recessions by severity
def classify_severity(gdp_decline):
    if gdp_decline <= -5:
        return 'Severe'
    else:
        return 'Less Severe'

asset_data['severity'] = asset_data['gdp_decline'].apply(
    classify_severity
)

print(asset_data.head())

# Calculate average returns by asset class and recession severity
severity_returns = asset_data.groupby(
    ['asset_class', 'severity']
)['asset_return'].mean()

severity_returns = severity_returns.unstack()

print(severity_returns)

# Compare asset returns by recession severity
ax = severity_returns.plot(
    kind='bar',
    figsize=(12, 6),
    title='Asset Returns During Severe vs. Less Severe Recessions'
)

plt.axhline(0, color='black', linestyle='--')
plt.xlabel('Asset Class')
plt.ylabel('Average Return (%)')
plt.legend(title='Recession Severity')
plt.tight_layout()

plt.show()

