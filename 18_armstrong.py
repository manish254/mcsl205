print("=== Armstrong Number ===")
n = int(input("Enter an integer: "))

digits = str(n)
power = len(digits)
total = sum(int(digit) ** power for digit in digits)

if total == n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
