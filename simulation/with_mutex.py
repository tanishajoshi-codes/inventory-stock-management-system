import threading
import time

stock = 100
THREADS = 10
ORDERS_PER_THREAD = 10

# Create a mutex lock
stock_lock = threading.Lock()


def place_order():
    global stock

    for _ in range(ORDERS_PER_THREAD):

        with stock_lock:

            if stock > 0:
                current_stock = stock

                time.sleep(0.001)

                stock = current_stock - 1


threads = []

for i in range(THREADS):
    thread = threading.Thread(target=place_order)
    threads.append(thread)
    thread.start()


for thread in threads:
    thread.join()


print("===== WITH MUTEX =====")
print("Initial Stock: 100")
print("Total Order Attempts:", THREADS * ORDERS_PER_THREAD)
print("Final Stock:", stock)
print("Expected Final Stock: 0")