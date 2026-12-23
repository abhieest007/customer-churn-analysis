-- Churn analysis on the historical customers (data/churn.db, table customers).
-- revenue_lost is the monthly charge of customers who left.

-- 1. Overall size of the problem
SELECT COUNT(*) AS customers,
       SUM(Churn = 'Yes') AS churned,
       ROUND(100.0 * SUM(Churn = 'Yes') / COUNT(*), 1) AS churn_pct,
       ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 0) AS revenue_lost,
       ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END)
             / SUM(MonthlyCharges), 1) AS revenue_lost_pct
FROM customers;

-- 2. Churn by contract
SELECT Contract,
       COUNT(*) AS customers,
       ROUND(100.0 * SUM(Churn = 'Yes') / COUNT(*), 1) AS churn_pct,
       ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 0) AS revenue_lost
FROM customers
GROUP BY Contract
ORDER BY churn_pct DESC;

-- 3. Churn by payment method
SELECT PaymentMethod,
       COUNT(*) AS customers,
       ROUND(100.0 * SUM(Churn = 'Yes') / COUNT(*), 1) AS churn_pct,
       ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 0) AS revenue_lost
FROM customers
GROUP BY PaymentMethod
ORDER BY churn_pct DESC;

-- 4. Churn by internet service
SELECT InternetService,
       COUNT(*) AS customers,
       ROUND(100.0 * SUM(Churn = 'Yes') / COUNT(*), 1) AS churn_pct,
       ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 0) AS revenue_lost
FROM customers
GROUP BY InternetService
ORDER BY churn_pct DESC;

-- 5. Churn by tech support
SELECT TechSupport,
       COUNT(*) AS customers,
       ROUND(100.0 * SUM(Churn = 'Yes') / COUNT(*), 1) AS churn_pct,
       ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 0) AS revenue_lost
FROM customers
GROUP BY TechSupport
ORDER BY churn_pct DESC;

-- 6. Churn by tenure band
SELECT CASE WHEN tenure <= 12 THEN '0-12 months'
            WHEN tenure <= 24 THEN '13-24 months'
            WHEN tenure <= 48 THEN '25-48 months'
            ELSE '49+ months' END AS tenure_band,
       COUNT(*) AS customers,
       ROUND(100.0 * SUM(Churn = 'Yes') / COUNT(*), 1) AS churn_pct,
       ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END), 0) AS revenue_lost
FROM customers
GROUP BY tenure_band
ORDER BY MIN(tenure);

-- 7. Does tenure still matter within the same contract type?
SELECT Contract,
       CASE WHEN tenure <= 12 THEN '0-12 months' ELSE '13+ months' END AS tenure_group,
       COUNT(*) AS customers,
       ROUND(100.0 * SUM(Churn = 'Yes') / COUNT(*), 1) AS churn_pct
FROM customers
GROUP BY Contract, tenure_group
ORDER BY Contract, tenure_group;

-- 8. Groups used in the cost-benefit workbook. They do not overlap.
SELECT CASE WHEN tenure <= 12 THEN 'Onboarding calls: first year'
            WHEN Contract = 'Month-to-month' THEN 'Annual plan discount: month-to-month after year one'
            WHEN TechSupport = 'No' THEN 'Tech support trial: on a contract, internet without tech support'
            ELSE 'Not targeted' END AS target_group,
       SUM(Churn = 'No') AS current_customers,
       ROUND(AVG(CASE WHEN Churn = 'No' THEN MonthlyCharges END), 2) AS avg_monthly_charge,
       ROUND(100.0 * SUM(Churn = 'Yes') / COUNT(*), 1) AS churn_pct
FROM customers
GROUP BY target_group
ORDER BY churn_pct DESC;
