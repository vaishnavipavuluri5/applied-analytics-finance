SELECT * REPLACE (
    CASE 
        WHEN "Aug 1929 to March 1933" = 'n/a' THEN '0'
        ELSE "Aug 1929 to March 1933"
    END AS "Aug 1929 to March 1933"
)
FROM read_csv("data-Asset-Class-Returns-During-Recessionary-Periods-z8WUq.csv");

SELECT * REPLACE (
    CASE 
        WHEN "Aug 1929 to March 1933" = 'n/a' THEN NULL
        ELSE "Aug 1929 to March 1933"
    END AS "Aug 1929 to March 1933"
)
FROM read_csv("data-Asset-Class-Returns-During-Recessionary-Periods-z8WUq.csv");
