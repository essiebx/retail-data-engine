import requests
import snowflake.connector
import os
import json
from dotenv import load_dotenv

# 1. Load credentials from our .env vault
load_dotenv()

def ingest_retail_data():
    # --- STEP 1: FETCH ---
    print("Fetching data from API... ")
    response = requests.get("https://fakestoreapi.com/products")
    products = response.json()

    # --- STEP 2: SAVE LOCALLY ---
    local_path = "data/products_raw.json"
    with open(local_path, "w") as f:
        json.dump(products, f)

    # --- STEP 3: CONNECT TO SNOWFLAKE ---
    ctx = snowflake.connector.connect(
        user=os.getenv('SNOWFLAKE_USER'),
        password=os.getenv('SNOWFLAKE_PASSWORD'),
        account=os.getenv('SNOWFLAKE_ACCOUNT'),
        warehouse=os.getenv('SNOWFLAKE_WAREHOUSE'),
        database=os.getenv('SNOWFLAKE_DATABASE'),
        schema=os.getenv('SNOWFLAKE_SCHEMA')
    )
    cs = ctx.cursor()
    cs.execute(f"USE WAREHOUSE {os.getenv('SNOWFLAKE_WAREHOUSE')}")

    try:
        # --- STEP 4: SETUP INFRASTRUCTURE ---
        print("Ensuring Stage and Table exist...")
        cs.execute("CREATE STAGE IF NOT EXISTS RETAIL_STAGE;")
        cs.execute("CREATE TABLE IF NOT EXISTS RAW_PRODUCTS (src_json VARIANT);")

        # --- STEP 5: BATCH UPLOAD ---
        print("Uploading to Snowflake Stage... ")
        cs.execute(f"PUT file://{os.path.abspath(local_path)} @RETAIL_STAGE AUTO_COMPRESS=TRUE OVERWRITE=TRUE")

        print("Landing data into RAW_PRODUCTS... ")
        cs.execute("""
            COPY INTO RAW_PRODUCTS
            FROM @RETAIL_STAGE/products_raw.json.gz
            FILE_FORMAT = (TYPE = 'JSON' STRIP_OUTER_ARRAY = TRUE)
            ON_ERROR = 'CONTINUE';
        """)
        
        print("Success! Data is now in the Bronze layer. 🥉")

    finally:
        cs.close()
        ctx.close()

if __name__ == "__main__":
    ingest_retail_data()