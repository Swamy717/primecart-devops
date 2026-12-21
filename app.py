
from prometheus_flask_exporter import PrometheusMetrics
from flask import Flask, render_template, redirect, url_for, session
import sqlite3
from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize Flask application
app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]

# Initialize Prometheus monitoring
metrics = PrometheusMetrics(app, group_by="url_rule")

# Database configuration
DB_PATH = Path(
    os.getenv(
        "DB_PATH",
        str(Path(__file__).with_name("ecommerce.db"))
    )
)


# Retrieve products from database
def get_products():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    products = connection.execute(
        "SELECT * FROM products"
    ).fetchall()

    connection.close()
    return [dict(product) for product in products]


# Homepage
@app.route("/")
def home():
    products = get_products()
    cart = session.get("cart", {})
    cart_items = []
    total_price = 0
    total_items = 0

    for product in products:
        quantity = cart.get(str(product["id"]), 0)

        if quantity > 0:
            item_total = product["price"] * quantity

            cart_items.append({
                **product,
                "quantity": quantity,
                "item_total": item_total
            })

            total_price += item_total
            total_items += quantity

    return render_template(
        "index.html",
        products=products,
        cart_items=cart_items,
        total_price=total_price,
        total_items=total_items
    )


# Add products to cart
@app.route("/add-to-cart/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    products = get_products()

    if not any(p["id"] == product_id for p in products):
        return "Product not found", 404

    cart = session.get("cart", {})
    product_key = str(product_id)

    cart[product_key] = cart.get(product_key, 0) + 1

    session["cart"] = cart

    return redirect(url_for("home"))


# Checkout and order processing
@app.route("/checkout", methods=["POST"])
def checkout():
    cart = session.get("cart", {})

    if not cart:
        return redirect(url_for("home"))

    products = get_products()
    total_amount = 0
    total_items = 0
    order_items = []

    for product in products:
        quantity = cart.get(str(product["id"]), 0)

        if quantity > 0:
            total_amount += product["price"] * quantity
            total_items += quantity

            order_items.append((
                product["id"],
                quantity,
                product["price"]
            ))

    if not order_items:
        return redirect(url_for("home"))

    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        with connection:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO orders
                (total_amount, total_items)
                VALUES (?, ?)
            """, (total_amount, total_items))

            order_id = cursor.lastrowid

            for item in order_items:
                cursor.execute("""
                    INSERT INTO order_items
                    (order_id, product_id, quantity, unit_price)
                    VALUES (?, ?, ?, ?)
                """, (order_id, *item))
    finally:
        connection.close()

    session.pop("cart", None)

    return render_template(
        "confirmation.html",
        order_id=order_id,
        total_amount=total_amount
    )


# Start Flask application
if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG") == "1")
