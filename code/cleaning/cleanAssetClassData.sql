SELECT *
FROM read_csv(
    'data-Asset-Class-Returns-During-Recessionary-Periods-z8WUq.csv',
    nullstr = 'n/a'
);

CREATE OR REPLACE TABLE asset_returns_raw AS
SELECT *
FROM read_csv(
    'data-Asset-Class-Returns-During-Recessionary-Periods-z8WUq.csv',
    nullstr = 'n/a'
);

SELECT *
FROM asset_returns_raw;

DESCRIBE asset_returns_raw;

ALTER TABLE asset_returns_raw
RENAME COLUMN column0 TO asset_class;

CREATE OR REPLACE TABLE asset_returns_wide AS
SELECT *
FROM asset_returns_raw
WHERE asset_class NOT IN (
    'GDP Decline % (Peak to Trough)',
    'Asset Class'
);

CREATE OR REPLACE TABLE gdp_decline_wide AS
SELECT *
FROM asset_returns_raw
WHERE asset_class = 'GDP Decline % (Peak to Trough)';

SELECT * FROM asset_returns_wide;
SELECT * FROM gdp_decline_wide;

CREATE OR REPLACE TABLE asset_returns_long AS
SELECT
    asset_class,
    recession_period,
    CAST(asset_return AS DOUBLE) AS asset_return
FROM asset_returns_wide
UNPIVOT INCLUDE NULLS (
    asset_return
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
FROM asset_returns_long;

CREATE OR REPLACE TABLE gdp_decline_long AS
SELECT
    recession_period,
    CAST(gdp_decline AS DOUBLE) AS gdp_decline
FROM gdp_decline_wide
UNPIVOT (
    gdp_decline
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
FROM gdp_decline_long;

CREATE OR REPLACE TABLE asset_returns_joined AS
SELECT
    a.asset_class,
    a.recession_period,
    a.asset_return,
    g.gdp_decline
FROM asset_returns_long AS a
LEFT JOIN gdp_decline_long AS g
    ON a.recession_period = g.recession_period;

SELECT *
FROM asset_returns_joined;

CREATE OR REPLACE TABLE asset_returns_clean AS
SELECT *,
    CASE
        WHEN asset_class IN (
            'US large-cap stocks',
            'US small-cap stocks',
            'Developed-markets stocks',
            'Emerging-markets stocks'
        ) THEN 'Stocks'

        WHEN asset_class IN (
            'Core bonds',
            'High-yield bonds',
            'Long-term Treasuries',
            'Cash'
        ) THEN 'Bonds and Cash'

        WHEN asset_class IN (
            'Commodities',
            'Gold',
            'REITs'
        ) THEN 'Real Assets'

        ELSE 'Other'
    END AS asset_category
FROM asset_returns_joined;

SELECT *
FROM asset_returns_clean;

SELECT
    COUNT(*) AS total_rows,
    COUNT(asset_return) AS available_returns,
    COUNT(*) - COUNT(asset_return) AS missing_returns,
    COUNT(DISTINCT asset_class) AS total_assets,
    COUNT(DISTINCT recession_period) AS total_recessions
FROM asset_returns_clean;

SELECT
    asset_category,
    COUNT(DISTINCT asset_class) AS number_of_assets
FROM asset_returns_clean
GROUP BY asset_category;

COPY asset_returns_clean
TO 'asset_returns_clean.csv'
(HEADER, DELIMITER ',');