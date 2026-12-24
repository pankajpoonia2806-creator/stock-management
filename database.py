import sqlite3

def create_table():
    conn = sqlite3.connect("stock.db")

    conn.execute("PRAGMA foreign_keys = ON")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()

create_table()
def save_product(user_id, name, price, stock):
    conn = sqlite3.connect("stock.db")
    conn.execute(
        "INSERT INTO products (user_id, name, price, stock) VALUES (?, ?, ?, ?)",
        (user_id, name, price, stock)
    )
    conn.commit()
    conn.close()
def get_products(user_id):
    conn = sqlite3.connect("stock.db")
    cursor = conn.execute(
        "SELECT name, price, stock FROM products WHERE user_id = ?",
        (user_id,)
    )
    products = cursor.fetchall()
    conn.close()
    return products
