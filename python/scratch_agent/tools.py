from langchain_core.tools import tool

prices = {
    "laptop": 50000,
    "headphone": 2000,
    "phone": 30000
}

@tool
def get_product_price(product_name: str) -> str:
    """Retrieve product price using product name."""

    price = prices.get(product_name.lower())

    if price is None:
        return "Price not found"

    return str(price)