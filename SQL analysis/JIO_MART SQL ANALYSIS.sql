USE jio_mart;

ALTER TABLE jiomart_clean_data
RENAME COLUMN ï»¿OrderID to orderid;

-- Q1. View all records
SELECT * FROM jiomart_clean_data;

-- Q2. Total number of records
SELECT COUNT(*) AS total_records
FROM jiomart_clean_data;

-- Q3. Check unique customers
SELECT COUNT(DISTINCT CustomerID) AS unique_customers
FROM jiomart_clean_data;

-- Q4. Check unique products
SELECT COUNT(DISTINCT ProductID) AS unique_products
FROM jiomart_clean_data;

-- Q5. Check unique categories
SELECT DISTINCT Category
FROM jiomart_clean_data;

-- Q6. Check unique regions
SELECT DISTINCT Region
FROM jiomart_clean_data;

-- Q7. Check NULL values in important columns
SELECT
    SUM(OrderID IS NULL) AS null_orderid,
    SUM(CustomerID IS NULL) AS null_customerid,
    SUM(ProductID IS NULL) AS null_productid,
    SUM(Sales IS NULL) AS null_sales,
    SUM(Profit IS NULL) AS null_profit
FROM jiomart_clean_data;

-- Q8. Check duplicate OrderIDs
SELECT OrderID, COUNT(*) AS order_count
FROM jiomart_clean_data
GROUP BY OrderID
HAVING COUNT(*) > 1;

-- Q9. Check duplicate OrderID and ProductID combinations
SELECT OrderID, ProductID, COUNT(*) AS duplicate_count
FROM jiomart_clean_data
GROUP BY OrderID, ProductID
HAVING COUNT(*) > 1;

-- Q10. Check all distinct payment methods
SELECT DISTINCT PaymentMethod
FROM jiomart_clean_data;


-- Q11. Total sales revenue
SELECT SUM(Sales) AS total_sales
FROM jiomart_clean_data;

-- Q12. Total profit
SELECT SUM(Profit) AS total_profit
FROM jiomart_clean_data;

-- Q13. Total quantity sold
SELECT SUM(Quantity) AS total_quantity_sold
FROM jiomart_clean_data;

-- Q14. Total orders
SELECT COUNT(DISTINCT OrderID) AS total_orders
FROM jiomart_clean_data;

-- Q15. Total customers
SELECT COUNT(DISTINCT CustomerID) AS total_customers
FROM jiomart_clean_data;

-- Q16. Average order value (AOV)
SELECT
    SUM(Sales) / COUNT(DISTINCT OrderID) AS average_order_value
FROM jiomart_clean_data;

-- Q17. Average profit per order
SELECT
    SUM(Profit) / COUNT(DISTINCT OrderID) AS average_profit_per_order
FROM jiomart_clean_data;

-- Q18. Overall profit margin
SELECT
    (SUM(Profit) / NULLIF(SUM(Sales), 0)) * 100 AS profit_margin_percentage
FROM jiomart_clean_data;

-- Q19. Average quantity per order
SELECT
    SUM(Quantity) / COUNT(DISTINCT OrderID) AS average_quantity_per_order
FROM jiomart_clean_data;

-- Q20. Total shipping cost
SELECT SUM(ShippingCost) AS total_shipping_cost
FROM jiomart_clean_data;




-- Q21. Sales by year
SELECT
    YEAR(`OrderDate.1`) AS order_year,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY YEAR(`OrderDate.1`)
ORDER BY order_year;

-- Q22. Sales by month
SELECT
    MONTH(`OrderDate.1`) AS order_month,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY MONTH(`OrderDate.1`)
ORDER BY order_month;

-- Q23. Sales by year and month
SELECT
    YEAR(`OrderDate.1`) AS order_year,
    MONTH(`OrderDate.1`) AS order_month,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY YEAR(`OrderDate.1`), MONTH(`OrderDate.1`)
ORDER BY order_year, order_month;

-- Q24. Sales by quarter
SELECT
    YEAR(`OrderDate.1`) AS order_year,
    QUARTER(`OrderDate.1`) AS order_quarter,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY YEAR(`OrderDate.1`), QUARTER(`OrderDate.1`)
ORDER BY order_year, order_quarter;

-- Q25. Daily sales analysis
SELECT
    DATE(`OrderDate.1`) AS order_date,
    SUM(Sales) AS daily_sales
FROM jiomart_clean_data
GROUP BY DATE(`OrderDate.1`)
ORDER BY order_date;

-- Q26. Best sales month
SELECT
    YEAR(`OrderDate.1`) AS order_year,
    MONTH(`OrderDate.1`) AS order_month,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY YEAR(`OrderDate.1`), MONTH(`OrderDate.1`)
ORDER BY total_sales DESC
LIMIT 1;

-- Q27. Month-over-month sales growth
WITH monthly_sales AS (
    SELECT
        YEAR(`OrderDate.1`) AS sales_year,
        MONTH(`OrderDate.1`) AS sales_month,
        SUM(Sales) AS total_sales
    FROM jiomart_clean_data
    GROUP BY YEAR(`OrderDate.1`), MONTH(`OrderDate.1`)
),
growth_data AS (
    SELECT
        sales_year,
        sales_month,
        total_sales,
        LAG(total_sales) OVER (
            ORDER BY sales_year, sales_month
        ) AS previous_month_sales
    FROM monthly_sales
)
SELECT
    sales_year,
    sales_month,
    total_sales,
    previous_month_sales,
    ((total_sales - previous_month_sales)
    / NULLIF(previous_month_sales, 0)) * 100 AS growth_percentage
FROM growth_data;

-- Q28. Year-over-year sales growth
WITH yearly_sales AS (
    SELECT
        YEAR(`OrderDate.1`) AS sales_year,
        SUM(Sales) AS total_sales
    FROM jiomart_clean_data
    GROUP BY YEAR(`OrderDate.1`)
),
growth_data AS (
    SELECT
        sales_year,
        total_sales,
        LAG(total_sales) OVER (
            ORDER BY sales_year
        ) AS previous_year_sales
    FROM yearly_sales
)
SELECT
    sales_year,
    total_sales,
    previous_year_sales,
    ((total_sales - previous_year_sales)
    / NULLIF(previous_year_sales, 0)) * 100 AS growth_percentage
FROM growth_data;





-- Q29. Sales by category
SELECT
    Category,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY Category
ORDER BY total_sales DESC;

-- Q30. Profit by category
SELECT
    Category,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY Category
ORDER BY total_profit DESC;

-- Q31. Sales by subcategory
SELECT
    SubCategory,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY SubCategory
ORDER BY total_sales DESC;

-- Q32. Profit by subcategory
SELECT
    SubCategory,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY SubCategory
ORDER BY total_profit DESC;

-- Q33. Top 10 products by sales
SELECT
    ProductID,
    ProductName,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY ProductID, ProductName
ORDER BY total_sales DESC
LIMIT 10;

-- Q34. Top 10 products by profit
SELECT
    ProductID,
    ProductName,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY ProductID, ProductName
ORDER BY total_profit DESC
LIMIT 10;

-- Q35. Bottom 10 products by profit
SELECT
    ProductID,
    ProductName,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY ProductID, ProductName
ORDER BY total_profit ASC
LIMIT 10;

-- Q36. Best-selling products by quantity
SELECT
    ProductID,
    ProductName,
    SUM(Quantity) AS total_quantity
FROM jiomart_clean_data
GROUP BY ProductID, ProductName
ORDER BY total_quantity DESC
LIMIT 10;

-- Q37. Category-wise average sales
SELECT
    Category,
    AVG(Sales) AS average_sales
FROM jiomart_clean_data
GROUP BY Category
ORDER BY average_sales DESC;





-- Q38. Sales by customer segment
SELECT
    Segment,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY Segment
ORDER BY total_sales DESC;

-- Q39. Profit by customer segment
SELECT
    Segment,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY Segment
ORDER BY total_profit DESC;

-- Q40. Top 10 customers by sales
SELECT
    CustomerID,
    CustomerName,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY CustomerID, CustomerName
ORDER BY total_sales DESC
LIMIT 10;

-- Q41. Top 10 customers by profit
SELECT
    CustomerID,
    CustomerName,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY CustomerID, CustomerName
ORDER BY total_profit DESC
LIMIT 10;

-- Q42. Number of orders per customer
SELECT
    CustomerID,
    CustomerName,
    COUNT(DISTINCT OrderID) AS total_orders
FROM jiomart_clean_data
GROUP BY CustomerID, CustomerName
ORDER BY total_orders DESC;

-- Q43. Average sales per customer
SELECT
    CustomerID,
    CustomerName,
    AVG(Sales) AS average_sales
FROM jiomart_clean_data
GROUP BY CustomerID, CustomerName
ORDER BY average_sales DESC;

-- Q44. Customer purchase frequency
SELECT
    CustomerID,
    CustomerName,
    COUNT(DISTINCT OrderID) AS purchase_frequency
FROM jiomart_clean_data
GROUP BY CustomerID, CustomerName
ORDER BY purchase_frequency DESC;





-- Q45. Sales by region
SELECT
    Region,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY Region
ORDER BY total_sales DESC;

-- Q46. Profit by region
SELECT
    Region,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY Region
ORDER BY total_profit DESC;

-- Q47. Sales by state
SELECT
    State,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY State
ORDER BY total_sales DESC;

-- Q48. Top 10 cities by sales
SELECT
    City,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY City
ORDER BY total_sales DESC
LIMIT 10;





-- Q49. Total discount amount
SELECT
    SUM(Discount_Amount) AS total_discount
FROM jiomart_clean_data;

-- Q50. Sales and profit by discount percentage
SELECT
    DiscountPct,
    SUM(Sales) AS total_sales,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY DiscountPct
ORDER BY DiscountPct;

-- Q51. Discount impact on profit
SELECT
    CASE
        WHEN DiscountPct = 0 THEN 'No Discount'
        WHEN DiscountPct <= 0.10 THEN 'Low Discount'
        WHEN DiscountPct <= 0.20 THEN 'Medium Discount'
        ELSE 'High Discount'
    END AS discount_group,
    SUM(Sales) AS total_sales,
    SUM(Profit) AS total_profit,
    AVG(Profit) AS average_profit
FROM jiomart_clean_data
GROUP BY discount_group
ORDER BY total_profit DESC;

-- Q52. Products with negative profit
SELECT
    ProductID,
    ProductName,
    SUM(Sales) AS total_sales,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY ProductID, ProductName
HAVING SUM(Profit) < 0
ORDER BY total_profit ASC;





-- Q53. Return status distribution
SELECT
    ReturnStatus,
    COUNT(*) AS total_records
FROM jiomart_clean_data
GROUP BY ReturnStatus;

-- Q54. Sales by return status
SELECT
    ReturnStatus,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY ReturnStatus
ORDER BY total_sales DESC;

-- Q55. Total returned orders
SELECT
    COUNT(DISTINCT OrderID) AS returned_orders
FROM jiomart_clean_data
WHERE ReturnStatus = 'Returned';






-- Q56. Sales by shipping mode
SELECT
    ShipMode,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY ShipMode
ORDER BY total_sales DESC;

-- Q57. Average shipping days by shipping mode
SELECT
    ShipMode,
    AVG(`shipping days`) AS average_shipping_days
FROM jiomart_clean_data
GROUP BY ShipMode
ORDER BY average_shipping_days;

-- Q58. Shipping cost by shipping mode
SELECT
    ShipMode,
    SUM(ShippingCost) AS total_shipping_cost
FROM jiomart_clean_data
GROUP BY ShipMode
ORDER BY total_shipping_cost DESC;






-- Q59. Sales by sales channel
SELECT
    SalesChannel,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY SalesChannel
ORDER BY total_sales DESC;

-- Q60. Profit by sales channel
SELECT
    SalesChannel,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY SalesChannel
ORDER BY total_profit DESC;

-- Q61. Sales by payment method
SELECT
    PaymentMethod,
    SUM(Sales) AS total_sales
FROM jiomart_clean_data
GROUP BY PaymentMethod
ORDER BY total_sales DESC;





-- Q62. Top 3 products in each category using RANK
WITH product_rank AS (
    SELECT
        Category,
        ProductName,
        SUM(Sales) AS total_sales,
        RANK() OVER (
            PARTITION BY Category
            ORDER BY SUM(Sales) DESC
        ) AS product_rank
    FROM jiomart_clean_data
    GROUP BY Category, ProductName
)
SELECT *
FROM product_rank
WHERE product_rank <= 3
ORDER BY Category, product_rank;

-- Q63. Regional sales contribution percentage
SELECT
    Region,
    SUM(Sales) AS regional_sales,
    (SUM(Sales) / (SELECT SUM(Sales)
                   FROM jiomart_clean_data)) * 100 AS sales_contribution_percentage
FROM jiomart_clean_data
GROUP BY Region
ORDER BY regional_sales DESC;

-- Q64. Category-wise profit contribution
SELECT
    Category,
    SUM(Profit) AS category_profit,
    (SUM(Profit) / (SELECT SUM(Profit)
                    FROM jiomart_clean_data)) * 100 AS profit_contribution_percentage
FROM jiomart_clean_data
GROUP BY Category
ORDER BY category_profit DESC;

-- Q65. Cumulative sales over time
WITH daily_sales AS (
    SELECT
        DATE(`OrderDate.1`) AS order_date,
        SUM(Sales) AS total_sales
    FROM jiomart_clean_data
    GROUP BY DATE(`OrderDate.1`)
)
SELECT
    order_date,
    total_sales,
    SUM(total_sales) OVER (
        ORDER BY order_date
    ) AS cumulative_sales
FROM daily_sales
ORDER BY order_date;

-- Q66. Highest-selling product in each region
WITH regional_product_sales AS (
    SELECT
        Region,
        ProductName,
        SUM(Sales) AS total_sales,
        RANK() OVER (
            PARTITION BY Region
            ORDER BY SUM(Sales) DESC
        ) AS product_rank
    FROM jiomart_clean_data
    GROUP BY Region, ProductName
)
SELECT *
FROM regional_product_sales
WHERE product_rank = 1
ORDER BY Region;

-- Q67. Sales by customer segment and year
SELECT
    Segment,
    YEAR(`OrderDate.1`) AS sales_year,
    SUM(Sales) AS total_sales,
    SUM(Profit) AS total_profit
FROM jiomart_clean_data
GROUP BY Segment, YEAR(`OrderDate.1`)
ORDER BY sales_year, total_sales DESC;

-- Q68. Customers spending above average
WITH customer_sales AS (
    SELECT
        CustomerID,
        CustomerName,
        SUM(Sales) AS total_customer_sales
    FROM jiomart_clean_data
    GROUP BY CustomerID, CustomerName
)
SELECT *
FROM customer_sales
WHERE total_customer_sales > (
    SELECT AVG(total_customer_sales)
    FROM customer_sales
)
ORDER BY total_customer_sales DESC;

-- Q69. Profit classification
SELECT
    ProductName,
    SUM(Profit) AS total_profit,
    CASE
        WHEN SUM(Profit) < 0 THEN 'Loss'
        WHEN SUM(Profit) = 0 THEN 'Break-even'
        WHEN SUM(Profit) <= 1000 THEN 'Low Profit'
        ELSE 'High Profit'
    END AS profit_category
FROM jiomart_clean_data
GROUP BY ProductName
ORDER BY total_profit DESC;

-- Q70. Category performance summary
SELECT
    Category,
    COUNT(DISTINCT ProductID) AS total_products,
    SUM(Quantity) AS total_quantity_sold,
    SUM(Sales) AS total_sales,
    SUM(Profit) AS total_profit,
    (SUM(Profit) / NULLIF(SUM(Sales), 0)) * 100 AS profit_margin_percentage
FROM jiomart_clean_data
GROUP BY Category
ORDER BY total_sales DESC;
