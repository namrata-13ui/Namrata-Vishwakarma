# SET OPERATIONS

# Create a set with duplicates
languages1 = {"Python", "Java", "C++", "Python", "Java"}

print("Set 1:", languages1)  # Duplicates removed automatically

# Create another set
languages2 = {"Python", "JavaScript", "Java"}

# Union
print("Union:", languages1.union(languages2))

# Intersection
print("Intersection:", languages1.intersection(languages2))

# Difference
print("Difference:", languages1.difference(languages2))


# TUPLE OPERATIONS

cities = ("Delhi", "Mumbai", "Pune", "Delhi", "Bhopal")

# Count occurrences
print("Count of Delhi:", cities.count("Delhi"))

# Find index
print("Index of Pune:", cities.index("Pune"))

# Check if city exists
if "Mumbai" in cities:
    print("Mumbai exists in tuple")
else:
    print("Mumbai does not exist in tuple")

# Try to modify tuple
try:
    cities[0] = "Chennai"
except TypeError:
    print("Error: Tuples are immutable and cannot be modified.")