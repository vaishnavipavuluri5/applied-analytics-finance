# Group 2: Finance & Assets Data Visualization

**Team:** Jacob Rodriguez, Vaishnavi Pavuluri, Gabe Gilbert, Huy Tran\
**Topic:** Finance\
**Tier:** 1 

## TL;DR

\- **Answer to question, in one sentence**:
Out of all assets observed, bonds were the least affected by market recessions and should be the central investment of a portfolio. 

\- **The strongest piece of evidence**:
Bonds had positive returns during all recessions and were among the least volatile assets.

\- **One thing that surprised us**:
We were surprised that stocks performed significantly worse than other asset classes during recessions, experiencing substantial negative returns and high volatility. 

## Question

\- **The shared question for your topic**:
How do different types of assets hold up in various market conditions?

\- **Our specific question**:
Which asset classes perform most consistently during economic recessions, and how does portfolio diversification affect investment risk and returns?

\- **Why it's worth answering**:
This question is worth answering because it helps investors understand which assets are more resilient during economic downturns and how diversification can help reduce losses and manage investment risk.


## Data

\- **Source**: MorningStar - https://www.morningstar.com/portfolios/which-asset-types-have-held-up-best-recessions (includes Asset Class Returns During Recessionary Periods dataset and Risk, Returns, and Correlations During Recessionary Periods dataset)

\- **Time range and size**: Both datasets cover eight historical economic recessions between August 1929 and April 2020.

\- **What one row represents**: In asset_returns_clean.csv, one row represents one asset class during one recessionary period. In risk_returns_clean.csv, one row represents one investment type during one recessionary period.

\- **Key columns**:

Asset Class Returns Dataset:
* asset_class: specific asset class such as gold, cash, etc.
* recession_period: start and end dates of the recession
* asset_return: percentage return of the asset during the recession
* gdp_decline: percentage decline in GDP from peak to trough, used to measure recession severity
* asset_category: broader asset classification - Stocks, Bonds and Cash, or Real Assets

Risk and Returns Dataset:
* investment_type: type of investment/portfolio
* recession_period: start and end dates of the recession
* correlation: correlation with stock returns
* annualized_return: annualized percentage return of the investment
* standard_deviation: measure of investment return volatility
* sharpe_ratio: measure of risk-adjusted investment performance
* gdp_decline: percentage decline in GDP from peak to trough

\- **Data Cleaning** \
We used SQL (DuckDB) through the DBCode extension in VS Code to clean and prepare both raw CSV datasets for Python analysis.

Key Processing Steps:

Removed unnecessary rows: Removed redundant headers and section labels that were not actual observations.

Standardized missing values: Converted n/a entries to NULL values. Missing observations were preserved.

Cleaned inconsistent formatting: Removed HTML tags and standardized negative signs to allow numerical analysis.

Restructured datasets: Used UNPIVOT to transform recession periods from separate columns into individual rows, for easier analysis.

Converted data types: Converted financial metrics and GDP decline values from strings to numerical data types.

Organized financial metrics: Used conditional statements and aggregation to restructure correlation, annualized return, standard deviation, and Sharpe ratio into separate columns.

Integrated GDP decline data: Used SQL joins to associate each observation with the corresponding recession's GDP decline.

Categorized asset classes: Created broader asset categories to compare between stocks, bonds and cash, and real assets.

Validated and exported data: Checked dataset dimensions, missing values, and column data types before exporting the processed datasets as CSV files.

The processed datasets were saved in data/processed/ and imported into Python using Pandas for exploratory data analysis, statistical summaries, and visualization with Matplotlib.

## Approach

\- How we explored the data first (EDA)

We began by cleaning and organizing the datasets to make them easier to analyze. We then examined the peak values of each asset category and compared their performance against one another. We also identified which assets had the lowest volatility to better understand their relative stability. Finally, we created visualizations using the cleaned datasets to identify potential trends, patterns, and relationships.

\- Where and how we used SQL

We used SQL during the data-cleaning process to organize the data and handle missing values by replacing them with NULL. Once the data was cleaned, we imported it into Python, where we created charts and visualizations to further explore and analyze the data.

\- The method used to answer the question, and why it fits

We approached the main research question by breaking it down into smaller, more specific questions that could be answered using our datasets. We then used data analysis and visualizations to answer each question before combining our findings to develop an overall conclusion. This approach worked well because we used two datasets, giving us a broader range of information to analyze. By examining specific aspects of the data rather than focusing only on the broader question, we were able to develop a more detailed and evidence-based conclusion.

## Findings

\- What you found

Greater recession severity is associated with lower returns for most asset classes, while defensive assets demonstrate the most resilience.

Bonds have generally performed well during recessions, while stocks have experienced significant declines. Cash, Gold, Core bonds, and Long term treasuries are all safer assets during a recession.

Diversification did not reduce the number of negative periods, but it did consistently lessen damage. Bonds provided most of the protection. This tell us that when it comes to protecting overall portfolio value from recessionary dips, bonds are pretty clearly the most effective option. Diversification portfolios see improved results when compared to stocks, but much of that improvement comes from the bonds within the portfolio."

Bonds gave the best balance of risk and return during recessions. This was illustrated through bonds experiencing the lowest risk metrics, along with the highest return metrics. 


\- End with a short answer to your question.

We found that out of all assets observed, bonds were the least affected by market recessions. With this observation, we concluded that within a diversified portfolio, assets bonds should be the central part of a portfolio if the overall goal is value stability. 



## How to Run

1\. Install: `pip install -r requirements.txt`

The primary Python libraries used in this project are Pandas and Matplotlib. DuckDB is used for SQL-based data cleaning and processing.

2\. Get the data (link or command, if it's not in the repo)

The raw datasets are included in the repository under data/raw/. The cleaned datasets are in the data/processed/ directory:

asset_returns_clean.csv

risk_returns_clean.csv

3\. Run the cleaning code (name the file)

Open the project in VS Code and connect to DuckDB using the DBCode extension.

Excute the SQL cleaning files to transform the raw datasets into processed CSV files. The processed CSV files are already included in the repository, so this step may be skipped if only focused on analysis and visualizations.

4\. Run the analysis code (name the file)

From the root directory of the repository:

Asset Class Performance

python code/analysis/Performance-of-Asset-Classes.py

Recession Severity Analysis

python code/analysis/Recession-Severity.py

Portfolio Diversification Analysis

python code/analysis/gabe_diversification_analysis.py

Risk-Return Analysis

python code/analysis/Jacob_risk_return_analysis.py

These scripts generate statistical summaries and visualizations used to answer our research question.

