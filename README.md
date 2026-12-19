# Inventory Stock Management System with Concurrent Order Processing

## 1. Project Overview

The Inventory Stock Management System is a web-based application developed using Python Flask and MySQL.

It helps manage products, customers, inventory, orders, and sales reports. The main focus of this project is to handle multiple simultaneous orders without allowing stock quantities to become negative or incorrect.

## 2. Problem Statement

When multiple customers try to purchase the same product simultaneously, race conditions can occur.

Without proper concurrency control, multiple orders may read the same stock quantity and cause incorrect inventory updates.

This project solves this problem using mutex locks and database-level row locking.

## 3. Objectives

- Manage product inventory.
- Maintain customer records.
- Process customer orders.
- Prevent overselling.
- Demonstrate race conditions.
- Implement concurrency control.
- Maintain order history.
- Generate sales and inventory reports.

## 4. Technologies Used

- Python
- Flask
- MySQL
- HTML
- CSS
- JavaScript
- Git and GitHub

## 5. Key Features

- Dashboard with sales and order statistics.
- Product management.
- Customer management.
- Order processing.
- Order history tracking.
- Low-stock monitoring.
- Sales reports.
- Concurrent order processing.

## 6. Operating System Concepts

This project demonstrates:

- Multithreading
- Race Condition
- Critical Section
- Mutual Exclusion
- Mutex Lock
- Concurrent Execution

Python's `threading.Lock()` is used to demonstrate mutual exclusion.

## 7. Database Concepts

This project uses MySQL concepts including:

- Relational Database Management
- Primary Keys and Foreign Keys
- SQL Transactions
- Stored Procedures
- Database Triggers
- Row-Level Locking
- Data Integrity

The `SELECT ... FOR UPDATE` statement is used to lock product records during order processing.

## 8. Concurrency Testing Results

A concurrency test was performed using 10 threads and 100 total order attempts.

| Parameter | Without Mutex | With Mutex |
|---|---:|---:|
| Initial Stock | 100 | 100 |
| Total Attempts | 100 | 100 |
| Final Stock | 87 | 0 |
| Race Condition | Yes | Prevented |

A separate database concurrency test was also performed:

- Initial Stock: 3
- Total Threads: 10
- Successful Orders: 3
- Failed Orders: 7
- Final Stock: 0

These results demonstrate that the database prevents overselling.

## 9. Project Structure

```text
inventory-stock-management-system/
│
├── app.py
├── backend/
│   ├── db.py
│   ├── products.py
│   ├── customers.py
│   ├── orders.py
│   └── reports.py
│
├── database/
│   └── schema.sql
│
├── simulation/
│   ├── without_mutex.py
│   └── with_mutex.py
│
├── templates/
├── static/
├── concurrent_test.py
├── requirements.txt
└── .gitignore
```

## 10. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/tanishajoshi-codes/inventory-stock-management-system.git
```

### Step 2: Open Project Folder

```bash
cd inventory-stock-management-system
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file in the project root directory.

Configure your local MySQL credentials:

```text
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=inventory_management
FLASK_SECRET_KEY=your_secret_key
```

### Step 7: Configure MySQL Database

Create the `inventory_management` database and execute the SQL statements from `database/schema.sql`.

### Step 8: Run Application

```bash
python app.py
```

Open the application at:

http://127.0.0.1:5000

## 11. Developer

**Tanisha Joshi**

B.Tech – Computer Science Engineering

GitHub: https://github.com/tanishajoshi-codes