import sqlite3
from langchain_core.tools import tool


@tool
def get_product_details(product_name: str) -> str:
    """Retrieve product details, including price and availability, from the SQLite database."""

    connection = sqlite3.connect("products.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT product_name, price, availability
        FROM products
        WHERE LOWER(product_name) = LOWER(?)
        """,
        (product_name,)
    )

    result = cursor.fetchone()
    connection.close()

    if result is None:
        return "Product not found."

    return str(result)




