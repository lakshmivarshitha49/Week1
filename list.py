# A program which demonstrating all list methods in one simple program
# Creating a list
fruits = ["apple", "banana", "cherry"]
print("Original List:", fruits)                  # Original List: ['apple', 'banana', 'cherry']

#  Adds an element at the end
fruits.append("orange")
print("Append:", fruits)                         # Append: ['apple', 'banana', 'cherry', 'orange']

#  Adds multiple elements
fruits.extend(["mango", "grapes"])
print("Extend:", fruits)                        # Extend: ['apple', 'banana', 'cherry', 'orange', 'mango', 'grapes']

# Inserts an element at a specific position
fruits.insert(1, "kiwi")
print("Insert:", fruits)                        #  Insert: ['apple', 'kiwi', 'banana', 'cherry', 'orange', 'mango', 'grapes'] 

# Removes a particular element
fruits.remove("banana")
print("Remove:", fruits)                       # Remove: ['apple', 'kiwi', 'cherry', 'orange', 'mango', 'grapes']

# Removes an element using index
fruits.pop(2)
print("Pop:", fruits)                         # Pop: ['apple', 'kiwi', 'orange', 'mango', 'grapes']

# Returns the index of an element
print("Index:", fruits.index("cherry"))       # Index: 1

# Counts how many times an element occurs
print("Count:", fruits.count("apple"))       # Count: 1

# Arranges elements in ascending order
fruits.sort()
print("Sort:", fruits)                      # Sort: ['apple', 'grapes', 'kiwi', 'mango', 'orange']

# Reverses the list
fruits.reverse()
print("Reverse:", fruits)                  # Reverse: ['orange', 'mango', 'kiwi', 'grapes', 'apple']

# Creates a copy of the list
new_fruits = fruits.copy()
print("Copy:", new_fruits)                # Copy: ['orange', 'mango', 'kiwi', 'grapes', 'apple']

# Removes all elements
fruits.clear()
print("Clear:", fruits)                  # Clear: []
