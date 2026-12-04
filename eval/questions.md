# Ask Your Data – Evaluation Questions

40 business questions over the Olist dataset, written the way stakeholders actually ask them.
Difficulty: 🟢 easy (one table) · 🟡 medium (joins + business rules) · 🔴 hard (CTEs, window functions, traps)

Note: the data covers Sep 2016 – Oct 2018. 2016 and late 2018 are incomplete months.

---

## 1. Sales (Sales Director)
1. 🟢 How many orders did we receive in 2018?
2. 🟡 What was our total revenue in 2017?
3. 🟡 What is our monthly revenue in 2017, month by month?
4. 🟡 What is our average order value (AOV)?
5. 🔴 How did monthly revenue change compared to the previous month, in percent?
6. 🔴 Which month had the highest revenue, and how much was it?
7. 🟡 On which day of the week do customers place the most orders?

## 2. Category & Product (Category Manager)
8. 🟡 What are the top 10 categories by revenue?
9. 🟡 Which category sold the most items?
10. 🔴 What share of total revenue does each of the top 5 categories have?
11. 🟡 What is the average price of products in the "health_beauty" category?
12. 🔴 Which categories grew the most in revenue from 2017 to 2018 (Jan–Aug)?

## 3. Customers (CRM Team)
13. 🟢 How many unique customers do we have?
14. 🟡 How many customers placed more than one order?
15. 🔴 What is our repeat purchase rate?
16. 🟡 How many new customers did we acquire each month in 2017?
17. 🔴 Who are our top 10 customers by total spend?

## 4. Logistics (Operations Manager)
18. 🟡 What is our late delivery rate?
19. 🟡 What is the average delivery time in days, from purchase to delivery?
20. 🔴 Which 5 customer states have the highest late delivery rate?
21. 🔴 How did the late delivery rate change month by month in 2018?
22. 🟡 What is the average shipping cost (freight) per order?

## 5. Sellers (Marketplace Team)
23. 🟢 How many sellers do we have?
24. 🟡 Who are the top 5 sellers by revenue?
25. 🟡 Which state do most of our sellers come from?
26. 🔴 Which sellers with at least 50 orders have the lowest average review score?

## 6. Payments (Finance)
27. 🟢 What percentage of payments are made by credit card?
28. 🟢 What is the average number of installments for credit card payments?
29. 🟡 What is the total amount paid by customers in 2017, including shipping?
30. 🟡 How many orders used a voucher?

## 7. Customer Experience (CX Team)
31. 🟢 What is our average review score?
32. 🟡 What percentage of reviews are 1-star?
33. 🔴 How much lower is the average review score for late deliveries compared to on-time deliveries?
34. 🟡 Which categories have the lowest average review score (min. 100 reviews)?

## 8. Geography (Regional Manager)
35. 🟡 What are the top 5 states by revenue?
36. 🟡 Which city has the most customers?
37. 🔴 What share of orders are shipped from a seller in a different state than the customer?

## 9. Trap questions – the system should say it cannot answer
38. What is our profit margin? *(no cost data in the database)*
39. What is our website conversion rate? *(no traffic/visit data)*
40. How many orders did we get in 2020? *(data ends in 2018 – should return 0 or say so, not invent numbers)*

---

## Metrics to add to metrics.md before evaluation
- **Average order value (AOV):** revenue / number of distinct orders (same order filter as revenue)
- **Repeat purchase rate:** customers (customer_unique_id) with 2+ orders / all customers
- **Delivery time:** days between order_purchase_timestamp and order_delivered_customer_date, delivered orders only
- **New customer:** a customer_unique_id in the month of their first order
