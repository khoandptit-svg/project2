products = [("A1",5), ("B2",3), ("A1",2), ("C3",7), ("B2",4)]
products_dict = {}
for sku, quantity in products: 
    if sku in products_dict:
        products_dict[sku] += quantity
    else:
        products_dict[sku] = quantity
print("Danh sách sản phẩm ko trùng SKU:", list(products_dict.items()))
