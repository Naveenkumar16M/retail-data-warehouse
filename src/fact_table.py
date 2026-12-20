import logging

def load_fact(conn):
    cur = None

    try:

        cur = conn.cursor()

        sql = """
        INSERT INTO fact_orders
        (
            source_order_item_id,
            order_id,
            customer_id,
            product_id,
            quantity,
            unit_price
        )
        SELECT
            s.order_item_id,
            s.order_id,
            c.customer_id,
            p.product_id,
            s.quantity,
            p.current_price
        FROM staging_orders s
        JOIN dim_customer c
            ON s.customer_id = c.customer_id
        JOIN dim_product p
            ON s.product_name = p.product_name
        ON CONFLICT (source_order_item_id) DO NOTHING
        RETURNING source_order_item_id;
        """

        cur.execute(sql)

        inserted_rows = cur.fetchall()
        count = len(inserted_rows)

        conn.commit()
        
        return count

    except Exception as e:
            conn.rollback()
            logging.error('Transaction rollback executed')
            logging.error(e)            
            raise

    finally:
        if cur is not None:
            cur.close()