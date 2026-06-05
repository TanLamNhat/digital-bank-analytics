select
    datefromparts(year(onboard_date), month(onboard_date), 1) as month_year,
    count(*) as total_customers,
    sum(is_churned) as total_churned_customers,
    avg(cast(is_churned as float)) * 100 as churn_rate_pct
from customers
group by
    year(onboard_date),
    month(onboard_date),
    datefromparts(year(onboard_date), month(onboard_date), 1)
order by
    month_year;