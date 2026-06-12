# Create a list of 5 student names
students = ["Rahul", "Priya", "Rohan", "Sneha", "Amit"]

# Add 2 more names
students.append("Ankit")
students.insert(2, "Neha")

# Remove a name
students.remove("Rohan")

# Delete by index
students.pop(1)

# Sort alphabetically
students.sort()

# Print in reverse order
print("Reverse Order:", students[::-1])

# Print first 3 elements
print("First 3 Elements:", students[:3])