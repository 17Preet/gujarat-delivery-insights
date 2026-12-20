-- One record per month, city and slot. Keep additive totals for weighted rates.
SELECT substr(day, 1, 7) AS month, city, slot,
       COUNT(*) AS orders,
       SUM(status='Delivered') AS delivered,
       SUM(status='Delivered' AND minutes>promise) AS late,
       SUM(CASE WHEN status='Delivered' THEN amount ELSE 0 END) AS sales
FROM orders GROUP BY 1,2,3 ORDER BY 1,2,3;
