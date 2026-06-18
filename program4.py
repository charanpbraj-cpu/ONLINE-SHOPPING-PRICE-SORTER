n = int(input("Enter the number of products: "))

products = []

for i in range(n):
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    products.append((name, price))

products.sort(key=lambda x: x[1])

print("\nProducts in ascending order of price:")
for name, price in products:
    print(name, "-", price)