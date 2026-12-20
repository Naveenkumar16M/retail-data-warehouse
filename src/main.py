import logging
from datetime import datetime
import os

os.makedirs('data/archive', exist_ok=True)

timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

log_file = f'data/archive/retail_pipeline_{timestamp}.log'

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    force=True
)

from extract import extract_customers, extract_products, extract_orders
from transform import transform_customers, transform_products
from load_dimensions import get_connection, load_customers, load_products,load_orders
from fact_table import load_fact



def main():

    logging.info("Starting Retail Data Warehouse pipeline")

    # 1. Extract
    customers = extract_customers()
    products = extract_products()
    orders = extract_orders()

    logging.info(f"Customers extracted: {len(customers)}")
    logging.info(f"Products extracted: {len(products)}")
    logging.info(f"orders extracted: {len(orders)}")

    # 2. Transform
    clean_customers = transform_customers(customers)
    clean_products = transform_products(products)

    logging.info(f"Clean customers: {len(clean_customers)}")
    logging.info(f"Clean products: {len(clean_products)}")

    # 3. Load
    conn = get_connection()

    try:
        customer_count = load_customers(conn, clean_customers)
        product_count = load_products(conn, clean_products)
        orders_count = load_orders(conn, orders)
        load_facts = load_fact(conn)


        logging.info(f"Customers inserted: {customer_count}")
        logging.info(f"Products inserted: {product_count}")
        logging.info(f"orders inserted: {orders_count}")
        logging.info(f"fact orders inserted: {load_facts}")

        logging.info("Dimension loading completed")

    finally:
        conn.close()

    logging.info("Pipeline completed successfully")


if __name__ == "__main__":
    main()
