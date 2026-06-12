# SET OPERATIONS

# Set with duplicates
languages1 = {"Python", "Java", "C++", "Python", "Java", "JavaScript"}

print("Set 1 (Duplicates Removed):", languages1)

# Another set
languages2 = {"Python", "Java", "Go"}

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

# Check existence
if "Mumbai" in cities:
    print("Mumbai exists in tuple")

# Try to modify tuple
try:
    cities[0] = "Chennai"
except TypeError:
    print("Error: Tuple cannot be modified (immutable)")