
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    return "Error: Division by zero!" if b == 0 else a / b

print("Simple Calculator")
a = float(input("Enter 1st number: "))
b = float(input("Enter 2nd number: "))
op = input("Operation (+,-,*,/): ")

ops = {"+": add, "-": subtract, "*": multiply, "/": divide}
print("Result:", ops.get(op, lambda a,b: "Invalid")(a, b))
