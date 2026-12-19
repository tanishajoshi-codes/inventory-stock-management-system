from backend.db import get_db_connection


# 1. Get Total Sales
def get_total_sales():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COALESCE(SUM(total_amount), 0)
        FROM orders
        WHERE status = 'SUCCESS'
    """)

    total = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return total


# 2. Get Total Orders
def get_total_orders():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM orders
        WHERE status = 'SUCCESS'
    """)

    total = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return total


# 3. Get Failed Orders
def get_failed_orders():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM orders
        WHERE status = 'FAILED'
    """)

    total = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return total


# 4. Get Low Stock Products
def get_low_stock_products():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM products
        WHERE stock_quantity <= low_stock_threshold
        ORDER BY stock_quantity ASC
    """)

    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return products