
import os
import sqlite3
import pytest

os.environ.setdefault("SECRET_KEY", "primecart-test-key")

import app as primecart
import database


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test_ecommerce.db"

    monkeypatch.setattr(primecart, "DB_PATH", test_db)
    monkeypatch.setattr(database, "DB_PATH", test_db)

    database.create_database()

    monkeypatch.setitem(primecart.app.config, "TESTING", True)
    monkeypatch.setitem(
        primecart.app.config, "SECRET_KEY", "test-secret-key"
    )

    with primecart.app.test_client() as client:
        yield client


# TC01 - Homepage
def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200


# TC02 - Invalid route
def test_invalid_route(client):
    response = client.get("/invalid-page")
    assert response.status_code == 404


# TC03 - Product listing
def test_product_listing(client):
    response = client.get("/")

    assert b"Laptop" in response.data
    assert b"Smartphone" in response.data
    assert b"Headphones" in response.data


# TC04 - Add to cart
def test_add_to_cart(client):
    response = client.post("/add-to-cart/1")

    assert response.status_code == 302

    with client.session_transaction() as session:
        assert session["cart"]["1"] == 1


# TC05 - Multiple quantities
def test_multiple_quantities(client):
    client.post("/add-to-cart/1")
    client.post("/add-to-cart/1")

    with client.session_transaction() as session:
        assert session["cart"]["1"] == 2


# TC06 - Invalid product
def test_invalid_product(client):
    response = client.post("/add-to-cart/999")

    assert response.status_code == 404


# TC07 - Empty cart checkout
def test_empty_checkout(client):
    response = client.post("/checkout")

    assert response.status_code == 302


# TC08 - Successful checkout
def test_successful_checkout(client):
    client.post("/add-to-cart/1")

    response = client.post("/checkout")

    assert response.status_code == 200


# TC09 - Database order verification
def test_order_database(client):
    client.post("/add-to-cart/1")
    client.post("/add-to-cart/3")

    client.post("/checkout")

    connection = sqlite3.connect(primecart.DB_PATH)

    try:
        order = connection.execute(
            "SELECT total_amount, total_items FROM orders"
        ).fetchone()

        assert order == (57000, 2)

        items = connection.execute(
            """
            SELECT product_id, quantity, unit_price
            FROM order_items
            ORDER BY product_id
            """
        ).fetchall()

        assert items == [
            (1, 1, 55000),
            (3, 1, 2000)
        ]
    finally:
        connection.close()


# TC10 - Cart clearance
def test_cart_clearance(client):
    client.post("/add-to-cart/1")
    client.post("/checkout")

    with client.session_transaction() as session:
        assert "cart" not in session
