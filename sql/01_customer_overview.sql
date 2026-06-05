select
    count(*) as total_customer,
    round(avg(cast(age as float)),1) as avg_age,
    round(avg(cast(is_churned as float)) * 100,1) as churn_rate_pct,
    round(count(case when kyc_status = 'verified' then 1 end) * 100.0 / count(*), 1) as kyc_verified_pct
from dbo.customers;