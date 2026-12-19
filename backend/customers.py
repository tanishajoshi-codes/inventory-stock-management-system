from backend.db import get_db_connection


# 1. Get All Customers
def get_all_customers():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM customers ORDER BY customer_id"
    )

    customers = cursor.fetchall()

    cursor.close()
    connection.close()

    return customers


# 2. Add New Customer
def add_customer(name, email, phone, address):
    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO customers
        (customer_name, email, phone, address)
        VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (name, email, phone, address))

    connection.commit()

    cursor.close()
    connection.close()


# 3. Update Customer
def update_customer(customer_id, name, email, phone, address):
    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        UPDATE customers
        SET customer_name = %s,
            email = %s,
            phone = %s,
            address = %s
        WHERE customer_id = %s
    """

    cursor.execute(
        query,
        (name, email, phone, address, customer_id)
    )

    connection.commit()

    cursor.close()
    connection.close()


# 4. Delete Customer
def delete_customer(customer_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM customers WHERE customer_id = %s",
        (customer_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()