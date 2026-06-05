declare @max_date date = (select cast(max(txn_date) as date) from transactions)
declare @max_month int = month(@max_date)
declare @max_year int = year(@max_date)

select
    -- Customer
    (select count(*)
     from customers) as total_customer,

    (select count(*)
     from customers
     where is_churned = 0) as customer_not_active,

    (select round(avg(cast(is_churned as float))*100,1)
     from customers) as churn_rate_pct,

    -- Transactions in last date
    (select count(*)
     from transactions
     where cast(txn_date as date) = @max_date
        and status = 'success') as last_transaction_date,

    (select round(sum(amount)/1e6,1)
     from transactions
     where cast(txn_date as date) = @max_date
        and status = 'success') as [last_transaction_date_amount (millions)],

    -- Data in last month
    (select count(distinct a.customer_id) from transactions t
    join accounts a
        on t.account_id = a.account_id
    where year(t.txn_date) = @max_year
        and month(t.txn_date) = @max_month
        and t.status = 'success') as last_month_mau,

    (select round(sum(amount)/1e9,2)
     from transactions t
     where year(t.txn_date) = @max_year
        and month(t.txn_date) = @max_month
        and status = 'success') as [last_month_total_amount (billions)]
