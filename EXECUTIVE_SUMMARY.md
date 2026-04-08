# Executive Summary

## Overview
This report analyzes customer orders, product performance, and geographic demand in the Amman Digital Market database. Cancelled orders and suspicious line items with quantities above 100 were excluded before analysis to improve data quality. The analysis focuses on revenue performance, order activity over time, city-level contribution, and category-level order value patterns.

## Finding 1
The cleaned dataset generated **48,701.50** in total revenue, showing that the marketplace is producing meaningful commercial activity after removing invalid transactions. This provides a strong baseline for evaluating city performance, sales trends, and product mix.

## Finding 2
Revenue and order activity vary over time, as shown in `output/monthly_revenue.png` and `output/weekly_orders.png`. The pattern is not perfectly stable, which suggests that customer demand fluctuates and should be monitored regularly rather than evaluated only at the total level.

## Finding 3
Average order value differs strongly across product categories. The ANOVA result was statistically significant (**F = 56.7853, p < 0.001**), which means category has a real impact on basket value rather than a random effect. This is also visible in `output/order_value_boxplot.png`.

## Recommendations
1. Prioritize the product categories that generate higher order values, since they contribute more value per transaction.
2. Use city-level revenue insights from `output/revenue_by_city.png` to focus marketing on the strongest-performing locations and support weaker ones with targeted campaigns.
3. Monitor monthly revenue and weekly order volume together so the business can detect demand shifts early and respond faster with promotions or inventory adjustments.