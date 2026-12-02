import pandas as pd
import matplotlib.pyplot as plt

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# Import SQL-cleaned dataset
asset_data = pd.read_csv('data/processed/asset_returns_clean.csv')

# Group returns by asset class
grouped = asset_data.groupby('asset_class')['asset_return']

# Calculate summary statistics
asset_average = grouped.mean()
asset_median = grouped.median()
asset_min = grouped.min()

def count_positive(x):
    return (x > 0).sum()

positive_count = grouped.apply(count_positive)
pos_percentage = (positive_count / grouped.count()) * 100

# Combine statistics into a dataframe
data = [asset_average, asset_median, asset_min,
        positive_count, pos_percentage]

stats_df = pd.concat(data, axis=1)

stats_df.columns = ['Average', 'Median', 'Min',
                    'Positive Count', 'Positive Percentage']

print(stats_df)

plt.figure()        # chart 1 gets its own window
ax1 = stats_df["Average"].plot(kind='bar', title='Average Asset Returns During Recessions')
ax1.bar_label(ax1.containers[0], fmt='%.1f')  # number on each bar
ax1.margins(y=0.1)  # extra space above/below so labels fit
plt.ylabel('Average Return (%)')
plt.xlabel('Asset Class')
plt.tight_layout()  # keep the long asset names from being cut off

plt.figure()        # chart 2 gets its own window
ax2 = stats_df["Positive Percentage"].plot(
    kind='bar', color='green',
    title='% of Recessions with Positive Returns')
ax2.bar_label(ax2.containers[0], fmt='%.0f%%')
ax2.set_ylim(0, 110)
plt.ylabel('Positive Percentage (%)')
plt.xlabel('Asset Class')
plt.tight_layout()

plt.show()
