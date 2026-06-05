select
    channel,
    count(*) as total_transactions,
    count(case when status = 'success' then 1 end) as total_success_transactions,
    count(case when status = 'failed' then 1 end) as total_failed_transactions,
    count(case when status = 'pending' then 1 end) as total_pending_transactions,
    round(count(case when status = 'success' then 1 end)*100.0/count(*),2) as success_rate_pct
from transactions
group by
    channel
order by
    success_rate_pct desc;