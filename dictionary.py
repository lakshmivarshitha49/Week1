# Creating a dictionary
student = {
    "name": "Varshitha",
    "age": 18,
    "branch": "CSE",
    "college": "Aditya Polytechnic"
}

print("Original Dictionary:", student)         # Original Dictionary: {'name': 'Varshitha', 'age': 18, 'branch': 'CSE', 'college': 'Aditya Polytechnic'}

# 1. get() - Accesses a value using key
print("Get:", student.get("name"))             # Get: Varshitha

# 2. keys() - Returns all keys
print("Keys:", student.keys())                 # Keys: dict_keys(['name', 'age', 'branch', 'college'])

# 3. values() - Returns all values
print("Values:", student.values())             # Values: dict_values(['Varshitha', 18, 'CSE', 'Aditya Polytechnic'])

# 4. items() - Returns key-value pairs
print("Items:", student.items())               # Items: dict_items([('name', 'Varshitha'), ('age', 18), ('branch', 'CSE'), ('college', 'Aditya Polytechnic')])

# 5. update() - Updates or adds elements
student.update({"age": 19})
print("Update:", student)                      # Update: {'name': 'Varshitha', 'age': 19, 'branch': 'CSE', 'college': 'Aditya Polytechnic'}

# 6. pop() - Removes a specified key
student.pop("branch")
print("Pop:", student)                        # Pop: {'name': 'Varshitha', 'age': 19, 'college': 'Aditya Polytechnic'}

# 7. popitem() - Removes the last inserted item
student.popitem()
print("Popitem:", student)                    # Popitem: {'name': 'Varshitha', 'age': 19}

# 8. setdefault() - Returns value of key or inserts default
student.setdefault("city", "Kakinada")
print("Setdefault:", student)                 # Setdefault: {'name': 'Varshitha', 'age': 19, 'city': 'Kakinada'}

# 9. copy() - Creates a copy
new_student = student.copy()
print("Copy:", new_student)                   # Copy: {'name': 'Varshitha', 'age': 19, 'city': 'Kakinada'}

# 10. fromkeys() - Creates dictionary from given keys
keys = ("name", "age", "course")
new_dict = dict.fromkeys(keys, "Unknown")
print("Fromkeys:", new_dict)                 # Fromkeys: {'name': 'Unknown', 'age': 'Unknown', 'course': 'Unknown'}

# 11. clear() - Removes all elements
student.clear()
print("Clear:", student)                     # Clear: {}
