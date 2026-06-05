with monthly_stats as (select datefromparts(year(t.txn_date), month(t.txn_date), 1) as month_year,
                              sum(t.amount)                                         as total_amount,
                              count(distinct a.customer_id)                         as mau
                       from transactions t
                                join accounts a
                                     on t.account_id = a.account_id
                       where t.status = 'success'
                       group by datefromparts(year(t.txn_date), month(t.txn_date), 1))

select
    month_year,
    round(total_amount/1e9,1) as [total_amount (billions)],
    mau,
    round(total_amount/mau,0) as arpu
from monthly_stats
order by
    month_year;