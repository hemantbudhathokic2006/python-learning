# Question 091: Build a calculator.

a = float(input("First number: "))
op = input("Operator (+ - * /): ")
b = float(input("Second number: "))
ops = {"+": lambda: a + b, "-": lambda: a - b,
       "*": lambda: a * b, "/": lambda: a / b if b else "Cannot divide by 0"}
print(ops[op]() if op in ops else "Invalid operator")
