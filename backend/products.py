from backend.db import get_db_connection


# 1. Get All Products
def get_all_products():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM products ORDER BY product_id")

    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return products


# 2. Add New Product
def add_product(name, description, price, stock, threshold):
    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO products
        (product_name, description, price, stock_quantity, low_stock_threshold)
        VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (name, description, price, stock, threshold)
    )

    connection.commit()

    cursor.close()
    connection.close()


# 3. Update Product
def update_product(product_id, name, description, price, stock, threshold):
    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        UPDATE products
        SET product_name = %s,
            description = %s,
            price = %s,
            stock_quantity = %s,
            low_stock_threshold = %s
        WHERE product_id = %s
    """

    cursor.execute(
        query,
        (name, description, price, stock, threshold, product_id)
    )

    connection.commit()

    cursor.close()
    connection.close()


# 4. Delete Product
def delete_product(product_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM products WHERE product_id = %s",
        (product_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()