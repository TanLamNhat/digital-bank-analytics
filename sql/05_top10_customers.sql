select top 10
    c.customer_id,
    c.full_name,
    c.city,
    c.segment,
    count(t.txn_id) as txn_count,
    round(sum(t.amount)/1e6,1) as [total_amount (millions)],
    round(avg(t.amount)/1e6,1) as [avg_amount (millions)],
    cast(max(t.txn_date) as date) as recent_transaction
from customers c
join accounts a
    on c.customer_id = a.customer_id
join transactions t
    on a.account_id = t.account_id
group by
    c.customer_id,
    c.full_name,
    c.city,
    c.segment
order by
    [total_amount (millions)] desc;
