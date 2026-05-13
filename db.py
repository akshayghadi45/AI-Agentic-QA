import sqlite3
import os

DB_NAME = "stock.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    # Create products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            hsn_code TEXT NOT NULL,
            gst_rate REAL NOT NULL,
            rate_price REAL NOT NULL,
            quantity INTEGER NOT NULL DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

def add_product(name, hsn_code, gst_rate, rate_price, quantity):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO products (name, hsn_code, gst_rate, rate_price, quantity)
            VALUES (?, ?, ?, ?, ?)
        ''', (name, hsn_code, gst_rate, rate_price, quantity))
        conn.commit()
    except sqlite3.IntegrityError:
        print(f"Product {name} already exists.")
    finally:
        conn.close()

def update_product(product_id, name, hsn_code, gst_rate, rate_price, quantity):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE products
        SET name = ?, hsn_code = ?, gst_rate = ?, rate_price = ?, quantity = ?
        WHERE id = ?
    ''', (name, hsn_code, gst_rate, rate_price, quantity, product_id))
    conn.commit()
    conn.close()

def update_quantity(product_id, quantity_change):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE products
        SET quantity = quantity + ?
        WHERE id = ?
    ''', (quantity_change, product_id))
    conn.commit()
    conn.close()

def get_all_products():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products')
    rows = cursor.fetchall()
    conn.close()

    products = []
    for row in rows:
        products.append({
            'id': row[0],
            'name': row[1],
            'hsn_code': row[2],
            'gst_rate': row[3],
            'rate_price': row[4],
            'quantity': row[5]
        })
    return products

def get_product_by_name(name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products WHERE name = ?', (name,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {
            'id': row[0],
            'name': row[1],
            'hsn_code': row[2],
            'gst_rate': row[3],
            'rate_price': row[4],
            'quantity': row[5]
        }
    return None

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM products WHERE id = ?', (product_id,))
    conn.commit()
    conn.close()

# Initialize db on import
init_db()
