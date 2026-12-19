from backend.db import get_db_connection


# 1. Get All Orders
def get_all_orders():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            o.order_id,
            c.customer_name,
            p.product_name,
            o.quantity,
            o.total_amount,
            o.status,
            o.failure_reason,
            o.order_time
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        JOIN products p ON o.product_id = p.product_id
        ORDER BY o.order_id DESC
    """

    cursor.execute(query)
    orders = cursor.fetchall()

    cursor.close()
    connection.close()

    return orders


# 2. Place Order
def place_order(customer_id, product_id, quantity):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.callproc(
            "place_order",
            (customer_id, product_id, quantity)
        )

        connection.commit()
        return True, "Order processed successfully!"

    except Exception as error:
        connection.rollback()
        return False, str(error)

    finally:
        cursor.close()
        connection.close()


# 3. Get Order History
def get_order_history():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            h.history_id,
            h.order_id,
            h.event_type,
            h.event_time,
            o.status,
            o.total_amount
        FROM order_history h
        JOIN orders o ON h.order_id = o.order_id
        ORDER BY h.history_id DESC
    """

    cursor.execute(query)
    history = cursor.fetchall()

    cursor.close()
    connection.close()

    return history