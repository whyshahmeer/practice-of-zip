# Q2. Create two lists: products and prices. 
# Display only the products whose price is greater than 500.

print("Products with Price Greater Than 500:\n")

products = ["Blue Lock Vol5", "Attack on Titan Vol2", "Tokyo Ghoul Vol2", "Black Clover Vol9", "Shadow Slave Vol3"]

prices = [1200, 450, 1800, 80, 1500]

for product, price in zip(products, prices):
    if price > 500:
        print(f"Product: {product} | Price: {price}$")
        
