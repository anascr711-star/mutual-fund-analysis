-- 1. Top NAV values
SELECT * FROM fact_nav ORDER BY nav DESC LIMIT 10;

-- 2. Lowest NAV values
SELECT * FROM fact_nav ORDER BY nav ASC LIMIT 10;

-- 3. Average NAV per scheme
SELECT scheme, AVG(nav)
FROM fact_nav
GROUP BY scheme;

-- 4. Max NAV per scheme
SELECT scheme, MAX(nav)
FROM fact_nav
GROUP BY scheme;

-- 5. Min NAV per scheme
SELECT scheme, MIN(nav)
FROM fact_nav
GROUP BY scheme;

-- 6. Records per scheme
SELECT scheme, COUNT(*)
FROM fact_nav
GROUP BY scheme;

-- 7. Latest NAV per scheme
SELECT scheme, MAX(date), nav
FROM fact_nav
GROUP BY scheme;

-- 8. Monthly average NAV
SELECT scheme, strftime('%Y-%m', date) as month, AVG(nav)
FROM fact_nav
GROUP BY scheme, month;

-- 9. High NAV days (> threshold example 100)
SELECT * FROM fact_nav WHERE nav > 100;

-- 10. NAV volatility (simple range)
SELECT scheme, (MAX(nav) - MIN(nav)) AS volatility
FROM fact_nav
GROUP BY scheme;