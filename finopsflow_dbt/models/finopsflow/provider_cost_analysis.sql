{{ config(materialized='table') }}

SELECT
    Provider,
    Currency,
    COUNT(*) AS Total_Records,
    ROUND(SUM(BilledCost), 4) AS Total_Billed_Cost,
    ROUND(SUM(EffectiveCost), 4) AS Total_Effective_Cost,
    ROUND(AVG(EffectiveCost), 4) AS Average_Effective_Cost
FROM {{ ref('stg_cloud_billing') }}
GROUP BY
    Provider,
    Currency
ORDER BY Total_Effective_Cost DESC