print("=== Sort List of Tuples: Lambda and Without Lambda ===")

students = [
    ("John", 80),
    ("Alex", 95),
    ("Bob", 70)
]

print("Original:", students)

using_lambda = sorted(students, key=lambda x: x[1])
print("Using lambda:", using_lambda)

def get_marks(student):
    return student[1]

without_lambda = sorted(students, key=get_marks)
print("Without lambda:", without_lambda)
