from concurrent.futures import ThreadPoolExecutor
from backend.db import get_db_connection
from datetime import datetime


PRODUCT_ID = 4
CUSTOMER_ID = 1
TOTAL_THREADS = 10


def place_concurrent_order(thread_number):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.callproc(
            "place_order",
            (CUSTOMER_ID, PRODUCT_ID, 1)
        )
        connection.commit()

        print(f"Thread {thread_number}: Order processed")

    except Exception as error:
        connection.rollback()
        print(f"Thread {thread_number}: Error - {error}")

    finally:
        cursor.close()
        connection.close()


def run_concurrency_test():

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT stock_quantity FROM products WHERE product_id = %s",
        (PRODUCT_ID,)
    )

    result = cursor.fetchone()

    if result is None:
        print("Product not found!")
        cursor.close()
        connection.close()
        return

    initial_stock = result[0]

    cursor.execute("SELECT COALESCE(MAX(order_id), 0) FROM orders")
    starting_order_id = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    print("\n===== CONCURRENCY TEST STARTED =====")
    print("Initial Stock:", initial_stock)
    print("Total Threads:", TOTAL_THREADS)

    with ThreadPoolExecutor(max_workers=TOTAL_THREADS) as executor:
        futures = [
            executor.submit(place_concurrent_order, i + 1)
            for i in range(TOTAL_THREADS)
        ]

        for future in futures:
            future.result()

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM orders
        WHERE order_id > %s
        GROUP BY status
    """, (starting_order_id,))

    results = dict(cursor.fetchall())

    cursor.execute(
        "SELECT stock_quantity FROM products WHERE product_id = %s",
        (PRODUCT_ID,)
    )

    final_stock = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    print("\n===== TEST RESULTS =====")
    print("Initial Stock:", initial_stock)
    print("Successful Orders:", results.get("SUCCESS", 0))
    print("Failed Orders:", results.get("FAILED", 0))
    print("Final Stock:", final_stock)


if __name__ == "__main__":
    run_concurrency_test()