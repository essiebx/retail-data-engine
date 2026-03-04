WITH products AS (
    SELECT * FROM {{ ref('stg_products') }}
)

SELECT
    product_id,
    title,
    price,
    category,
    CASE 
        WHEN price > 50 THEN 'Premium'
        ELSE 'Value'
    END AS price_tier
FROM products
