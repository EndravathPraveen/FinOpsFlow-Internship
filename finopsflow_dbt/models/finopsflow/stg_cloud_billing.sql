{{ config(materialized='view') }}

SELECT
    Provider,
    AccountId,
    Currency,
    CAST(BillingStartDate AS DATE) AS BillingStartDate,
    CAST(BillingEndDate AS DATE) AS BillingEndDate,
    Service,
    ServiceType,
    Region,
    Resource,
    UsageQuantity,
    UsageUnit,
    BilledCost,
    EffectiveCost
FROM standardized_cloud_billing
WHERE Provider IS NOT NULL
  AND BilledCost IS NOT NULL
  AND EffectiveCost IS NOT NULL