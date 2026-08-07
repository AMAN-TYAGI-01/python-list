students = ["Rahul", "Amit", "Neha"]

# Add
students.append("Priya")
print(students)

# Insert
students.insert(1, "Riya")
print(students)

# Remove
students.remove("Amit")
print(students)

# Count
print(students.count("Rahul"))

# Index
print(students.index("Neha"))

# Sort
students.sort()
print(students)

# Reverse
students.reverse()
print(students)

# Copy
new_students = students.copy()
print(new_students)

# Clear
students.clear()
print(students)