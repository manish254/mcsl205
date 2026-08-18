print("=== LCM ===")
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

x, y = abs(a), abs(b)
gcd = x
temp = y

while temp != 0:
    gcd, temp = temp, gcd % temp

if a == 0 or b == 0:
    lcm = 0
else:
    lcm = abs(a * b) // gcd

print("LCM =", lcm)
