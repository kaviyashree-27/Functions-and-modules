import math
def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def mul(a, b):
    return a * b
def div(a, b):
    if b == 0:
        return 0
    else:
        return a / b
def mod(a, b):
    return a % b
def power(a, b):
    return pow(a, b)
def square_root(a, b):
    return math.sqrt(a)
n1 = float(input("Enter no 1:"))
n2 = float(input("Enter no 2:"))
print("\n1. Add\n2. Subtraction\n3. Multiplication\n4. Division\n5. Modulus\n6. power\n7. Square root\n8. Exit")
ch = int(input("Enter your choice:"))
if ch == 1:
    print("Addition res:", add(n1, n2))
elif ch == 2:
    print("Subtraction res:", sub(n1, n2))
elif ch == 3:
    print("Multiple res:", mul(n1, n2))
elif ch == 4:
    print("Division res:", div(n1, n2))
elif ch == 5:
    print("Modulus res:", mod(n1, n2))
elif ch == 6:
    print("Power res:", power(n1, n2))
elif ch == 7:
    print("Square root of:", n1, "is", square_root(n1, n2))
elif ch == 8:
    print("Exit")


