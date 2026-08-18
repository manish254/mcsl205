print("=== Count Vowels, Consonants and Spaces ===")
text = input("Enter a sentence: ")

vowels = consonants = spaces = 0

for ch in text:
    if ch == " ":
        spaces += 1
    elif ch.isalpha():
        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels =", vowels)
print("Consonants =", consonants)
print("Spaces =", spaces)
