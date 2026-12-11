import sqlite3

connection = sqlite3.connect("products.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        price REAL,
        availability TEXT
    )
""")

products = [
    ("Laptop", 50000, "In Stock"),
    ("Phone", 25000, "Out of Stock"),
    ("Headphones", 3000, "In Stock"),
    ("Tablet", 18000, "In Stock")
]

cursor.execute("DELETE FROM products")

cursor.executemany("""
    INSERT INTO products (product_name, price, availability)
    VALUES (?, ?, ?)
""", products)

connection.commit()
cursor.execute("SELECT * FROM products")


rows = cursor.fetchall()

print(rows)
connection.close()