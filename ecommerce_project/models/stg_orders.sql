select
    cast(order_id as integer) as order_id,
    cast(customer_id as integer) as customer_id,
    cast(order_date as date) as order_date,
    lower(trim(order_status)) as order_status,
    lower(trim(payment_method)) as payment_method
from raw.orders