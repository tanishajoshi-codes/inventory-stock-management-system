import mysql.connector
from backend.db import get_db_connection


# 1. Get All Orders
def get_all_orders():
    connection = None
    cursor = None

    try:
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
        return cursor.fetchall()

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# 2. Place Order
def place_order(customer_id, product_id, quantity):
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.callproc(
            "place_order",
            (customer_id, product_id, quantity)
        )

        # Get the status of the order just inserted
        cursor.execute("""
            SELECT status, failure_reason
            FROM orders
            WHERE order_id = LAST_INSERT_ID()
        """)

        order = cursor.fetchone()

        connection.commit()

        if order is None:
            return False, "Unable to retrieve order status."

        status, failure_reason = order

        if status == "SUCCESS":
            return True, "Order placed successfully!"

        return False, f"Order failed: {failure_reason}"

    except Exception as error:

        if connection and connection.is_connected():
            connection.rollback()

        return False, f"Order processing error: {error}"

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# 3. Get Order History
def get_order_history():
    connection = None
    cursor = None

    try:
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
        return cursor.fetchall()

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()