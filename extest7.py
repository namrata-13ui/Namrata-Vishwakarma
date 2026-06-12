# Create dictionary of students
students = {
    "Rahul": {"age": 20, "marks": 85},
    "Priya": {"age": 21, "marks": 90},
    "Rohan": {"age": 19, "marks": 78}
}

# Add a new student
students["Sneha"] = {"age": 22, "marks": 92}

# Update marks of existing student
students["Rahul"]["marks"] = 88

# Delete a student
del students["Rohan"]

# Check if key exists
if "Priya" in students:
    print("Priya exists in dictionary")

# Print all keys
print("\nKeys:")
for key in students.keys():
    print(key)

# Print all values
print("\nValues:")
for value in students.values():
    print(value)

# Print all items
print("\nItems:")
for item in students.items():
    print(item)

# Convert student names to list
student_names = list(students.keys())
print("\nStudent Names List:", student_names)