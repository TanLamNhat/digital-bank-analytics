select
    datefromparts(year(t.txn_date), month(t.txn_date),1) as txn_date,
    count(distinct customer_id) as mau,
    count(*) as total_transactions,
    round(sum(t.amount)/1e9, 2) as [total_amount (billions)]
from transactions t
join accounts a
    on t.account_id = a.account_id
where
    t.status = 'success'
group by
    year(t.txn_date),
    month(t.txn_date),
    datefromparts(year(t.txn_date), month(t.txn_date),1)
order by
    txn_date;