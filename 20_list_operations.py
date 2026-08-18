print("=== Basic List Operations ===")
numbers = list(map(int, input("Enter integers separated by spaces: ").split()))

print("Maximum =", max(numbers))
print("Minimum =", min(numbers))
print("Sum =", sum(numbers))
print("Reversed =", numbers[::-1])
