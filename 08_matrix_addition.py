print("=== 3x3 Matrix Addition ===")
print("Enter Matrix A: type 3 rows, with 3 integers per row.")
a = []
for i in range(3):
    row = list(map(int, input(f"Row {i + 1}: ").split()))
    while len(row) != 3:
        print("Please enter exactly 3 integers, e.g. 1 2 3")
        row = list(map(int, input(f"Row {i + 1}: ").split()))
    a.append(row)

print("Enter Matrix B: type 3 rows, with 3 integers per row.")
b = []
for i in range(3):
    row = list(map(int, input(f"Row {i + 1}: ").split()))
    while len(row) != 3:
        print("Please enter exactly 3 integers, e.g. 1 2 3")
        row = list(map(int, input(f"Row {i + 1}: ").split()))
    b.append(row)

result = []
for i in range(3):
    row = []
    for j in range(3):
        row.append(a[i][j] + b[i][j])
    result.append(row)

print("\nSum of the matrices:")
for row in result:
    print(*row)
