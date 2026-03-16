product = {"id": 101, "name": "USB Drive", "price": 15.99}
print(f"Product name: {product['name']}")
print(f"Price: ${product.get('price')}")
print(f"Description: {product.get('description', 'No description')}")


#4.2 Dictionary lồng nhau (nested dictionary)
people = {
    "p1": {"name": "An", "age": 30},
    "p2": {"name": "Khoa", "age": 25}
}
print(people["p1"]["name"])  
print(people["p2"]["age"])   