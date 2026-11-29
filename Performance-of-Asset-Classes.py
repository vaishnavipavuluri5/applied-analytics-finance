import pandas as pd
import matplotlib.pyplot as plt

pd.set_option('display.max_columns', None)  # show every column
pd.set_option('display.width', None)        # fit output to the terminal

asset_data = pd.read_csv(
    'data-Asset-Class-Returns-During-Recessionary-Periods-z8WUq.csv',
    index_col=0)

asset_average = asset_data.mean(axis=1)
asset_median = asset_data.median(axis=1)
asset_min = asset_data.min(axis=1)

positive_count = (asset_data > 0).sum(axis=1)
pos_percentage = (positive_count / asset_data.count(axis=1)) * 100

data = [asset_average, asset_median, asset_min,
        positive_count, pos_percentage]
stats_df = pd.concat(data, axis=1)
stats_df.columns = ['Average', 'Median', 'Min',
                    'Positive Count', 'Positive Percentage']
print(stats_df)

plt.figure()        # chart 1 gets its own window
ax1 = stats_df["Average"].plot(kind='bar', title='Average Asset Returns')
ax1.bar_label(ax1.containers[0], fmt='%.1f')  # number on each bar
ax1.margins(y=0.1)  # extra space above/below so labels fit
plt.ylabel('Average Return (%)')
plt.tight_layout()  # keep the long asset names from being cut off

plt.figure()        # chart 2 gets its own window
ax2 = stats_df["Positive Percentage"].plot(
    kind='bar', color='green',
    title='% of Recessions with Positive Returns')
ax2.bar_label(ax2.containers[0], fmt='%.0f%%')  # e.g. "57%"
ax2.set_ylim(0, 110)
plt.ylabel('Positive Percentage (%)')
plt.tight_layout()

plt.show()          # open both chart windows
