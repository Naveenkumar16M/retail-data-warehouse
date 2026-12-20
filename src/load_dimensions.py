
from pandas import DataFrame
import psycopg
import logging
import getpass


def get_connection():
    password =  getpass.getpass("Enter PostgreSQL password: ")
    
    conn = psycopg.connect(
        host='localhost',
        dbname='retail_dw',
        user='postgres',
        password= password
    )
    return conn


"""def load_customers(conn, cleaned_df):

    customers = list(
        cleaned_df.itertuples(index=False, name=None)
    )

    cur = conn.cursor()

    sql = \"""
        INSERT INTO dim_customer
        (customer_id, customer_name, city)
        VALUES (%s, %s, %s)
        ON CONFLICT (customer_id) DO update
        set city = excluded.city , customer_name = excluded.customer_name
        RETURNING customer_id, customer_name, city, (xmax = 0) AS inserted;
    \"""

    cur.executemany(sql, customers, returning=True)

    inserted_rows = []

    while True:
        if cur.description is not None:
            inserted_rows.extend(cur.fetchall())

        if not cur.nextset():
            break

    count = len(inserted_rows)

    conn.commit()
    cur.close()

    return count  """

def load_customers(conn, cleaned_df):
    cur = None
    
    try:
        customers = list(
                            cleaned_df.itertuples(index=False, name=None)
                        )

        cur = conn.cursor()

        sql = """
        INSERT INTO dim_customer
        (customer_id, customer_name, city)
        VALUES (%s, %s, %s)
        ON CONFLICT (customer_id) DO update
        set city = excluded.city , customer_name = excluded.customer_name
        RETURNING customer_id, customer_name, city, (xmax = 0) AS inserted;
        """

        cur.executemany(sql, customers, returning=True)

        inserted_rows = []

        while True:
            if cur.description is not None:
                inserted_rows.extend(cur.fetchall())

            if not cur.nextset():
                break

        count = len(inserted_rows)

        conn.commit()

        return count
        logging.info('Transaction commit executed')
        
        logging.info('Rows updated/ Inserted: %s', count)
        
        df2 = DataFrame(inserted_rows)
        df2.to_csv('data/archive/inserted_rec_dim_customer.csv',index = False)
        
        
        
    except Exception as e:
            conn.rollback()
            logging.error('Transaction rollback executed')
            logging.error(e)            
            raise
            
    finally:
        if cur is not None:
            cur.close()
        #conn.close() 
             

        


"""def load_products(conn, cleaned_df):

    cur = None

    products = list(
        cleaned_df.itertuples(index=False, name=None)
    )

    cur = conn.cursor()

    sql = \"""
        INSERT INTO dim_product
        (product_name, category, brand, current_price)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (product_name) DO NOTHING
        RETURNING product_name
    \"""

    cur.executemany(sql, products, returning=True)

    inserted_rows = []

    while True:
        if cur.description is not None:
            inserted_rows.extend(cur.fetchall())

        if not cur.nextset():
            break

    count = len(inserted_rows)

    conn.commit()
    cur.close()

    return count"""

def load_products(conn, cleaned_df):

    cur = None
    
    try:
        products = list(
                        cleaned_df.itertuples(index=False, name=None)
                        )      

        cur = conn.cursor()

        sql = """
        INSERT INTO dim_product
        (product_name, category, brand, current_price)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (product_name) DO NOTHING
        RETURNING product_name
        """

        cur.executemany(sql, products, returning=True)

        inserted_rows = []

        while True:
            if cur.description is not None:
                inserted_rows.extend(cur.fetchall())

            if not cur.nextset():
                break

        count = len(inserted_rows)
        df2 = DataFrame(inserted_rows)
        df2.to_csv('data/archive/inserted_rec_dim_product.csv',index = False)

        conn.commit()
        return count
        logging.info('Transaction commit executed')
        
        logging.info('Rows updated/ Inserted: %s', count)
        
        
    except Exception as e:
            conn.rollback()
            logging.error('Transaction rollback executed')
            logging.error(e)            
            raise

    finally:
        if cur is not None:
            cur.close()

def load_orders(conn,df):
    cur = None
    
    try:
        orders = list(
                        df.itertuples(index=False, name=None)
                        )

        cur = conn.cursor()

        # Clear previous staging data
        cur.execute("TRUNCATE TABLE staging_orders")
        logging.info('Staging table truncated')

        sql = """
        INSERT INTO staging_orders
        (order_item_id, order_id, customer_id, product_name,quantity)
        VALUES (%s, %s, %s, %s,%s)
        RETURNING order_item_id
        """

        cur.executemany(sql, orders, returning=True)

        inserted_rows = []

        while True:
            if cur.description is not None:
                inserted_rows.extend(cur.fetchall())

            if not cur.nextset():
                break

        count = len(inserted_rows)

        conn.commit()
        return count

        df2 = DataFrame(inserted_rows)
        df2.to_csv('data/archive/inserted_rec_dim_order.csv',index = False)

        logging.info('Transaction commit executed')
                
        logging.info('Rows updated/ Inserted: %s', count)
                

    except Exception as e:
        conn.rollback()
        logging.error("Order loading failed: %s", e)
        raise

    finally:
        if cur is not None:
            cur.close()