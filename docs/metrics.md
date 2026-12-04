# Business Metrics

## Revenue
- Definition: product sales value, excluding shipping cost.
- Column: SUM(order_items.price)
- Orders included: all except order_status 'canceled' and 'unavailable'.
- Discounts: vouchers are recorded as a payment type, not deducted from price, so price is still the correct sales value.
- Example:
  SELECT SUM(oi.price)
  FROM order_items oi
  JOIN orders o ON oi.order_id = o.order_id
  WHERE o.order_status NOT IN ('canceled', 'unavailable')

## Total Paid
- Definition: total amount paid by customers, including shipping.
- Column: SUM(payments.payment_value)
- Use only when the question is about payments or what customers paid, not for revenue.

## Late Delivery
- Definition: an order is late if the customer received it after the promised delivery day.
- Rule: CAST(order_delivered_customer_date AS DATE) > CAST(order_estimated_delivery_date AS DATE)
- Compare dates, not timestamps: the estimated date is stored as midnight, so comparing timestamps would wrongly mark same-day deliveries as late.
- Orders included: only order_status = 'delivered' with a non-null order_delivered_customer_date.
- Late delivery rate = late orders / delivered orders.

- Date: use orders.order_purchase_timestamp to assign revenue to a period (day, month, year).

- Note: comparing timestamps instead of dates gives 8.1% instead of 6.8% (about 1,250 orders wrongly counted as late).