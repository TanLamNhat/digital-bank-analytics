select
    c.segment,
    count(distinct c.customer_id) as total_customers,
    round(count(distinct c.customer_id) * 100 / sum(count(distinct c.customer_id)) over(),1) as pct_customer,
    round(sum(t.amount)/1e9,2) as [total_amount (billions)],
    round(sum(t.amount) * 100 / sum(sum(t.amount)) over(),1) as pct_amount,
    round(avg(t.amount),0) as avg_amount
from customers c
join accounts a
    on c.customer_id = a.customer_id
join transactions t
    on a.account_id = t.account_id
where
    t.status = 'success'
group by
    c.segment
order by
    [total_amount (billions)] desc;