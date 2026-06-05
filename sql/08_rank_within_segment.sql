with customer_revenue as (select c.customer_id,
                                 c.full_name,
                                 c.segment,
                                 round(sum(t.amount) / 1e6, 1) as [total_amount (millions)]
                          from customers c
                                   join accounts a
                                        on c.customer_id = a.customer_id
                                   join transactions t
                                        on a.account_id = t.account_id
                          where t.status = 'success'
                          group by c.customer_id,
                                   c.full_name,
                                   c.segment),

ranked as (select *,
                row_number() over(partition by segment order by [total_amount (millions)] desc) as rank_by_segment
         from customer_revenue)

select
    *
from ranked
where rank_by_segment <= 3
order by
    segment,
    rank_by_segment;
