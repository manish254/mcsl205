print("=== GCD ===")
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

a, b = abs(a), abs(b)
while b != 0:
    a, b = b, a % b

print("GCD =", a)
