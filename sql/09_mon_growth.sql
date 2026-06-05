with monthly_revenue as (select datefromparts(year(txn_date), month(txn_date), 1) as month_year,
                                round(sum(amount)/1e9,1) as [total_amount (billions)]
                        from transactions
                        where status = 'success'
                        group by
                            datefromparts(year(txn_date),month(txn_date), 1))

select
    month_year,
    [total_amount (billions)],
    lag([total_amount (billions)]) over(order by month_year) as pre_month_year,
    round(([total_amount (billions)] - lag([total_amount (billions)]) over(order by month_year))
                                    / lag([total_amount (billions)]) over(order by month_year) * 100, 1) as mon_growth_pct
from monthly_revenue
order by month_year;



