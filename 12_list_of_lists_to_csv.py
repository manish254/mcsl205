import csv

print("=== List of Lists to CSV and Read CSV ===")

data = [
    ["Name", "Marks"],
    ["Amit", 85],
    ["Rahul", 90],
    ["Priya", 88]
]

filename = "students.csv"

with open(filename, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("CSV written:", filename)
print("CSV contents:")

with open(filename, "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
