# Question 185: Build a simple shopping cart with a total bill.

cart = [("Pen", 20, 3), ("Book", 300, 2)]
total = 0
for name, price, qty in cart:
    print(name, price * qty)
    total += price * qty
print("Total:", total)
