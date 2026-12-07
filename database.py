

import sqlite3
import os
from pathlib import Path

DB_PATH = Path(
    os.getenv(
        "DB_PATH",
        str(Path(__file__).with_name("ecommerce.db"))
    )
)

DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def create_database():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)

    cursor.executemany("""
        INSERT OR IGNORE INTO products (id, name, price)
        VALUES (?, ?, ?)
    """, [
        (1, "Laptop", 55000),
        (2, "Smartphone", 25000),
        (3, "Headphones", 2000)
    ])

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            total_amount REAL NOT NULL,
            total_items INTEGER NOT NULL,
            order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    """)

    connection.commit()
    connection.close()

    print("Database and order tables created successfully!")

if __name__ == "__main__":
    create_database()
