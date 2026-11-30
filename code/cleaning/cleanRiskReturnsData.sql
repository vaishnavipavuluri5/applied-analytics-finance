CREATE OR REPLACE TABLE risk_returns_raw AS
SELECT *
FROM read_csv(
    'data-Risk-Returns-and-Correlations-Recessionary-Periods-Ool6p.csv',
    nullstr = 'n/a',
    all_varchar = true
);

SELECT *
FROM risk_returns_raw;

DESCRIBE risk_returns_raw;

ALTER TABLE risk_returns_raw
RENAME COLUMN "X.1" TO row_label;

SELECT *
FROM risk_returns_raw;

CREATE OR REPLACE TABLE risk_returns_numbered AS
SELECT *,
    ROW_NUMBER() OVER () AS row_id
FROM risk_returns_raw;

SELECT *
FROM risk_returns_numbered
ORDER BY row_id;

CREATE OR REPLACE TABLE risk_returns_labeled AS
SELECT *,
    CASE
        WHEN row_id = 1 THEN 'GDP Decline'
        WHEN row_id BETWEEN 3 AND 6 THEN 'Correlation'
        WHEN row_id BETWEEN 8 AND 11 THEN 'Total Return'
        WHEN row_id BETWEEN 13 AND 16 THEN 'Standard Deviation'
        WHEN row_id BETWEEN 18 AND 21 THEN 'Sharpe Ratio'
        ELSE NULL
    END AS metric
FROM risk_returns_numbered;

SELECT row_id, row_label, metric
FROM risk_returns_labeled
ORDER BY row_id;

-- Remove unnecessary section heading rows
CREATE OR REPLACE TABLE risk_returns_wide AS
SELECT *
FROM risk_returns_labeled
WHERE metric IS NOT NULL;

SELECT *
FROM risk_returns_wide
ORDER BY row_id;

-- Transform data from wide to long format
CREATE OR REPLACE TABLE risk_returns_long AS
SELECT
    row_label,
    metric,
    recession_period,
    metric_value
FROM risk_returns_wide
UNPIVOT INCLUDE NULLS (
    metric_value
    FOR recession_period IN (
        "Aug 1929 to March 1933",
        "Nov 1973 to March 1975",
        "Jan 1980 to July 1980",
        "July 1981 to Nov 1982",
        "July 1990 to March 1991",
        "March 2001 to Nov 2001",
        "Dec 2007 to June 2009",
        "Feb 2020 to Apr 2020"
    )
);

SELECT *
FROM risk_returns_long;

-- Remove HTML tags from financial values
CREATE OR REPLACE TABLE risk_returns_no_html AS
SELECT
    row_label,
    metric,
    recession_period,
    REGEXP_REPLACE(metric_value, '<[^>]*>', '', 'g') AS metric_value
FROM risk_returns_long;

SELECT *
FROM risk_returns_no_html;

-- Standardize negative signs
CREATE OR REPLACE TABLE risk_returns_standardized AS
SELECT
    row_label,
    metric,
    recession_period,
    REPLACE(metric_value, '–', '-') AS metric_value
FROM risk_returns_no_html;

SELECT *
FROM risk_returns_standardized;

-- Convert financial values to numeric data type
CREATE OR REPLACE TABLE risk_returns_numeric AS
SELECT
    row_label,
    metric,
    recession_period,
    CAST(metric_value AS DOUBLE) AS metric_value
FROM risk_returns_standardized;

SELECT *
FROM risk_returns_numeric;

DESCRIBE risk_returns_numeric;

-- Separate GDP decline data
CREATE OR REPLACE TABLE risk_gdp_decline AS
SELECT
    recession_period,
    metric_value AS gdp_decline
FROM risk_returns_numeric
WHERE metric = 'GDP Decline';

SELECT *
FROM risk_gdp_decline;

-- Separate investment metrics
CREATE OR REPLACE TABLE investment_metrics AS
SELECT
    row_label AS investment_type,
    metric,
    recession_period,
    metric_value
FROM risk_returns_numeric
WHERE metric != 'GDP Decline';

SELECT *
FROM investment_metrics;

-- Restructure financial metrics into separate columns
CREATE OR REPLACE TABLE investment_metrics_wide AS
SELECT
    investment_type,
    recession_period,
    MAX(CASE
        WHEN metric = 'Correlation' THEN metric_value
    END) AS correlation,
    MAX(CASE
        WHEN metric = 'Total Return' THEN metric_value
    END) AS annualized_return,
    MAX(CASE
        WHEN metric = 'Standard Deviation' THEN metric_value
    END) AS standard_deviation,
    MAX(CASE
        WHEN metric = 'Sharpe Ratio' THEN metric_value
    END) AS sharpe_ratio
FROM investment_metrics
GROUP BY investment_type, recession_period;

SELECT *
FROM investment_metrics_wide;

-- Join investment metrics with GDP decline data
CREATE OR REPLACE TABLE risk_returns_clean AS
SELECT
    i.investment_type,
    i.recession_period,
    i.correlation,
    i.annualized_return,
    i.standard_deviation,
    i.sharpe_ratio,
    g.gdp_decline
FROM investment_metrics_wide AS i
LEFT JOIN risk_gdp_decline AS g
    ON i.recession_period = g.recession_period;

SELECT *
FROM risk_returns_clean;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT investment_type) AS total_investments,
    COUNT(DISTINCT recession_period) AS total_recessions
FROM risk_returns_clean;

SELECT
    investment_type,
    COUNT(*) AS total_rows
FROM risk_returns_clean
GROUP BY investment_type;

SELECT
    COUNT(*) - COUNT(correlation) AS missing_correlations,
    COUNT(*) - COUNT(annualized_return) AS missing_returns,
    COUNT(*) - COUNT(standard_deviation) AS missing_standard_deviations,
    COUNT(*) - COUNT(sharpe_ratio) AS missing_sharpe_ratios,
    COUNT(*) - COUNT(gdp_decline) AS missing_gdp_declines
FROM risk_returns_clean;

-- Export cleaned risk and returns dataset
COPY risk_returns_clean
TO 'risk_returns_clean.csv'
(HEADER, DELIMITER ',');

