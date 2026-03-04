SELECT
    SRC_JSON:id::int AS product_id,
    SRC_JSON:title::string AS title,
    SRC_JSON:price::float AS price,
    SRC_JSON:category::string AS category
FROM {{ source('retail_db', 'raw_products') }}