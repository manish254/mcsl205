print("=== Binary Search ===")
print("Enter a SORTED list of integers.")
numbers = list(map(int, input("List: ").split()))
target = int(input("Element to search: "))

low, high = 0, len(numbers) - 1
found = False

while low <= high:
    mid = (low + high) // 2

    if numbers[mid] == target:
        found = True
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

if found:
    print("Element found at index", mid)
else:
    print("Element not found")
