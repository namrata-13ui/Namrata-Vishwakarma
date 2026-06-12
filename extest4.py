import os

# Create file with 3 employees
with open("employees.txt", "w") as file:
    file.write("Rahul\n")
    file.write("Priya\n")
    file.write("Rohan\n")

# Read and print file
print("Initial Employees:")
with open("employees.txt", "r") as file:
    print(file.read())

# Append 2 more employees
with open("employees.txt", "a") as file:
    file.write("Sneha\n")
    file.write("Amit\n")

# Read updated file
print("Updated Employees:")
with open("employees.txt", "r") as file:
    print(file.read())

# Delete file
os.remove("employees.txt")

# Verify deletion
if os.path.exists("employees.txt"):
    print("File exists.")
else:
    print("File deleted successfully.")