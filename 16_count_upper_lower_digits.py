print("=== Count Digits, Uppercase and Lowercase ===")
text = input("Enter a sentence: ")

digits = uppercase = lowercase = 0

for ch in text:
    if ch.isdigit():
        digits += 1
    elif ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1

print("Digits =", digits)
print("Uppercase =", uppercase)
print("Lowercase =", lowercase)
