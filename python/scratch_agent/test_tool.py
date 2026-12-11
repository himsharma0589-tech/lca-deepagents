from tools import get_product_price


result = get_product_price.invoke({"product_name": "laptop"})
print(result)

print(type(get_product_price))
print(get_product_price.name)
print(get_product_price.description)
print(get_product_price.args)