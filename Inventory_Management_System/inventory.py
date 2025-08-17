import sqlite3

DB_NAME = "inventory.db"

def get_connection():
    # thread-safe for Flask dev server
    return sqlite3.connect(DB_NAME, check_same_thread=False)

# CREATE
def add_product(name, category, quantity, price, reorder_level):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO products (name, category, quantity, price, reorder_level)
        VALUES (?, ?, ?, ?, ?)
    """, (name, category, quantity, price, reorder_level))
    conn.commit()
    conn.close()

# READ (all)
def view_products():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    rows = cur.fetchall()
    conn.close()
    return rows

# READ (one)
def get_product(product_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE product_id = ?", (product_id,))
    row = cur.fetchone()
    conn.close()
    return row

# UPDATE (only the fields you pass)
def update_product(product_id, quantity=None, price=None, reorder_level=None):
    conn = get_connection()
    cur = conn.cursor()

    if quantity is not None:
        cur.execute("UPDATE products SET quantity = ? WHERE product_id = ?", (quantity, product_id))
    if price is not None:
        cur.execute("UPDATE products SET price = ? WHERE product_id = ?", (price, product_id))
    if reorder_level is not None:
        cur.execute("UPDATE products SET reorder_level = ? WHERE product_id = ?", (reorder_level, product_id))

    conn.commit()
    conn.close()

# DELETE
def delete_product(product_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE product_id = ?", (product_id,))
    conn.commit()
    conn.close()

# Sell product
import sqlite3

def sell_product(product_id, sold_qty):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE products SET quantity = quantity - ? WHERE product_id = ?", (sold_qty, product_id))
    conn.commit()
    conn.close()
