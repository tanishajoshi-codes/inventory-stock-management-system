import os
from pathlib import Path

from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv

from backend.products import get_all_products, add_product, delete_product
from backend.customers import get_all_customers, add_customer
from backend.orders import get_all_orders, place_order, get_order_history
from backend.reports import (
    get_total_sales,
    get_total_orders,
    get_failed_orders,
    get_low_stock_products
)

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Initialize Flask application
app = Flask(__name__)

app.secret_key = os.getenv("FLASK_SECRET_KEY")


# ---------------- DASHBOARD ----------------

@app.route("/")
def index():
    try:
        return render_template(
            "index.html",
            total_sales=get_total_sales(),
            total_orders=get_total_orders(),
            failed_orders=get_failed_orders(),
            low_stock=get_low_stock_products()
        )
    except Exception as error:
        return f"Dashboard Error: {error}"


# ---------------- PRODUCTS ----------------

@app.route("/products")
def products():
    return render_template(
        "products.html",
        products=get_all_products()
    )


@app.route("/add_product", methods=["POST"])
def add_new_product():

    add_product(
        request.form["product_name"],
        request.form["description"],
        request.form["price"],
        request.form["stock_quantity"],
        request.form["low_stock_threshold"]
    )

    flash("Product added successfully!")
    return redirect(url_for("products"))


@app.route("/delete_product/<int:product_id>")
def remove_product(product_id):

    delete_product(product_id)

    flash("Product deleted successfully!")
    return redirect(url_for("products"))


# ---------------- CUSTOMERS ----------------

@app.route("/customers")
def customers():
    return render_template(
        "customers.html",
        customers=get_all_customers()
    )


@app.route("/add_customer", methods=["POST"])
def add_new_customer():

    add_customer(
        request.form["customer_name"],
        request.form["email"],
        request.form["phone"],
        request.form["address"]
    )

    flash("Customer added successfully!")
    return redirect(url_for("customers"))


# ---------------- ORDERS ----------------

@app.route("/orders")
def orders():
    return render_template(
        "orders.html",
        orders=get_all_orders(),
        customers=get_all_customers(),
        products=get_all_products()
    )


@app.route("/place_order", methods=["POST"])
def create_order():

    success, message = place_order(
        int(request.form["customer_id"]),
        int(request.form["product_id"]),
        int(request.form["quantity"])
    )

    flash(message)
    return redirect(url_for("orders"))


# ---------------- ORDER HISTORY ----------------

@app.route("/order_history")
def order_history():
    return render_template(
        "order_history.html",
        history=get_order_history()
    )


# ---------------- REPORTS ----------------

@app.route("/reports")
def reports():
    return render_template(
        "reports.html",
        total_sales=get_total_sales(),
        total_orders=get_total_orders(),
        failed_orders=get_failed_orders(),
        low_stock=get_low_stock_products()
    )


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    app.run(debug=True)