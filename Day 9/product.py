n = int(input())
product = {}
for i in range(n):
    name, price = input().split()
    product[name] = int(price)
name, new_price = input().split()
if name in product:
    product[name] = int(new_price)
    for key in product:
        print(f"{key}: {product[key]}")
else:
    print("Product Not Found")
