import csv

print("=== Dictionary to CSV and Read CSV ===")

data = {
    "Name": "Manish",
    "Age": 27,
    "Course": "BCA"
}

filename = "dictionary.csv"

with open(filename, "w", newline="") as file:
    writer = csv.writer(file)
    for key, value in data.items():
        writer.writerow([key, value])

print("CSV written:", filename)
print("CSV contents:")

with open(filename, "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
