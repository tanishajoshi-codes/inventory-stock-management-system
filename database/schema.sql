-- ==========================================
-- INVENTORY STOCK MANAGEMENT SYSTEM
-- Database Setup
-- ==========================================

CREATE DATABASE IF NOT EXISTS inventory_management;

USE inventory_management;


-- ==========================================
-- 1. PRODUCTS TABLE
-- ==========================================

CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    description VARCHAR(255),
    price DECIMAL(10,2) NOT NULL,
    stock_quantity INT NOT NULL DEFAULT 0,
    low_stock_threshold INT DEFAULT 5,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CHECK (price >= 0),
    CHECK (stock_quantity >= 0)
);


-- ==========================================
-- 2. CUSTOMERS TABLE
-- ==========================================

CREATE TABLE IF NOT EXISTS customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(15),
    address VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- ==========================================
-- 3. ORDERS TABLE
-- ==========================================

CREATE TABLE IF NOT EXISTS orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    status ENUM('SUCCESS', 'FAILED') NOT NULL,
    failure_reason VARCHAR(255),
    order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    FOREIGN KEY (product_id)
        REFERENCES products(product_id),

    CHECK (quantity > 0)
);


-- ==========================================
-- 4. ORDER HISTORY TABLE
-- ==========================================

CREATE TABLE IF NOT EXISTS order_history (
    history_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    event_type VARCHAR(50) NOT NULL,
    event_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (order_id)
        REFERENCES orders(order_id)
);


-- ==========================================
-- 5. INDEXES
-- ==========================================

CREATE INDEX idx_product_name
ON products(product_name);

CREATE INDEX idx_customer_email
ON customers(email);

CREATE INDEX idx_order_status
ON orders(status);

CREATE INDEX idx_order_time
ON orders(order_time);


-- ==========================================
-- 6. SAMPLE PRODUCTS
-- ==========================================

INSERT INTO products
(product_name, description, price, stock_quantity, low_stock_threshold)
SELECT 'Laptop', 'High performance laptop', 55000, 5, 2
WHERE NOT EXISTS (
    SELECT 1 FROM products WHERE product_name = 'Laptop'
);

INSERT INTO products
(product_name, description, price, stock_quantity, low_stock_threshold)
SELECT 'Mouse', 'Wireless mouse', 500, 10, 3
WHERE NOT EXISTS (
    SELECT 1 FROM products WHERE product_name = 'Mouse'
);

INSERT INTO products
(product_name, description, price, stock_quantity, low_stock_threshold)
SELECT 'Mechanical Keyboard', 'Gaming keyboard', 1500, 8, 2
WHERE NOT EXISTS (
    SELECT 1 FROM products WHERE product_name = 'Mechanical Keyboard'
);

INSERT INTO products
(product_name, description, price, stock_quantity, low_stock_threshold)
SELECT 'Bluetooth Headphones', 'Wireless headphones', 2500, 3, 2
WHERE NOT EXISTS (
    SELECT 1 FROM products WHERE product_name = 'Bluetooth Headphones'
);

INSERT INTO products
(product_name, description, price, stock_quantity, low_stock_threshold)
SELECT '24-inch LED Monitor', 'Full HD monitor', 12000, 4, 2
WHERE NOT EXISTS (
    SELECT 1 FROM products WHERE product_name = '24-inch LED Monitor'
);


-- ==========================================
-- 7. SAMPLE CUSTOMERS
-- ==========================================

INSERT INTO customers
(customer_name, email, phone, address)
SELECT 'Rahul Sharma', 'rahul@gmail.com', '9876543210', 'Delhi'
WHERE NOT EXISTS (
    SELECT 1 FROM customers WHERE email = 'rahul@gmail.com'
);

INSERT INTO customers
(customer_name, email, phone, address)
SELECT 'Priya Verma', 'priya@gmail.com', '9876543211', 'Dehradun'
WHERE NOT EXISTS (
    SELECT 1 FROM customers WHERE email = 'priya@gmail.com'
);

INSERT INTO customers
(customer_name, email, phone, address)
SELECT 'Aman Joshi', 'aman@gmail.com', '9876543212', 'Haldwani'
WHERE NOT EXISTS (
    SELECT 1 FROM customers WHERE email = 'aman@gmail.com'
);

INSERT INTO customers
(customer_name, email, phone, address)
SELECT 'Neha Singh', 'neha@gmail.com', '9876543213', 'Lucknow'
WHERE NOT EXISTS (
    SELECT 1 FROM customers WHERE email = 'neha@gmail.com'
);

INSERT INTO customers
(customer_name, email, phone, address)
SELECT 'Rohit Kumar', 'rohit@gmail.com', '9876543214', 'Noida'
WHERE NOT EXISTS (
    SELECT 1 FROM customers WHERE email = 'rohit@gmail.com'
);


-- ==========================================
-- 8. ORDER HISTORY TRIGGER
-- ==========================================

DROP TRIGGER IF EXISTS after_order_insert;

DELIMITER //

CREATE TRIGGER after_order_insert
AFTER INSERT ON orders
FOR EACH ROW
BEGIN

    INSERT INTO order_history (order_id, event_type)
    VALUES (
        NEW.order_id,
        CONCAT('ORDER_', NEW.status)
    );

END //

DELIMITER ;


-- ==========================================
-- 9. ORDER PROCESSING PROCEDURE
-- ==========================================

DROP PROCEDURE IF EXISTS place_order;

DELIMITER //

CREATE PROCEDURE place_order(
    IN p_customer_id INT,
    IN p_product_id INT,
    IN p_quantity INT
)
BEGIN

    DECLARE v_stock INT;
    DECLARE v_price DECIMAL(10,2);
    DECLARE v_total DECIMAL(10,2);
    DECLARE v_product_found INT DEFAULT 1;

    DECLARE CONTINUE HANDLER FOR NOT FOUND
        SET v_product_found = 0;

    IF p_quantity <= 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Quantity must be greater than zero';
    END IF;

    START TRANSACTION;

    SELECT stock_quantity, price
    INTO v_stock, v_price
    FROM products
    WHERE product_id = p_product_id
    FOR UPDATE;

    IF v_product_found = 0 THEN

        ROLLBACK;

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Product not found';

    END IF;

    SET v_total = v_price * p_quantity;

    IF v_stock >= p_quantity THEN

        UPDATE products
        SET stock_quantity = stock_quantity - p_quantity
        WHERE product_id = p_product_id;

        INSERT INTO orders
        (customer_id, product_id, quantity, total_amount, status)
        VALUES
        (p_customer_id, p_product_id, p_quantity, v_total, 'SUCCESS');

    ELSE

        INSERT INTO orders
        (customer_id, product_id, quantity, total_amount, status, failure_reason)
        VALUES
        (p_customer_id, p_product_id, p_quantity, v_total,
         'FAILED', 'Insufficient stock');

    END IF;

    COMMIT;

END //

DELIMITER ;