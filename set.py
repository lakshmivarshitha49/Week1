# Creating a set
fruits = {"apple", "banana", "cherry"}

print("Original Set:", fruits)                      # Original Set: {'apple', 'banana', 'cherry'}
# 1. add() - Adds one element
fruits.add("orange")
print("Add:", fruits)                              # Add: {'apple', 'banana', 'cherry', 'orange'}                            

# 2. update() - Adds multiple elements
fruits.update(["mango", "grapes"])
print("Update:", fruits)                          # Update: {'apple', 'banana', 'cherry', 'orange', 'mango', 'grapes'}

# 3. remove() - Removes a specified element
fruits.remove("banana")
print("Remove:", fruits)                          # Remove: {'apple', 'cherry', 'orange', 'mango', 'grapes'}

# 4. discard() - Removes an element if present
fruits.discard("apple")
print("Discard:", fruits)                         # Discard: {'cherry', 'orange', 'mango', 'grapes'}

# 5. pop() - Removes an arbitrary element
fruits.pop()
print("Pop:", fruits)                             # Pop: {'orange', 'mango', 'grapes'}

# 6. copy() - Creates a copy
new_fruits = fruits.copy()
print("Copy:", new_fruits)                       # Copy: {'orange', 'mango', 'grapes'}

# 7. union() - Combines two sets
a = {1, 2, 3}
b = {3, 4, 5}
print("Union:", a.union(b))                      # Union: {1, 2, 3, 4, 5}

# 8. intersection() - Common elements
print("Intersection:", a.intersection(b))        # Intersection: {3}

# 9. difference() - Elements in first set only
print("Difference:", a.difference(b))             # Difference: {1, 2}

# 10. symmetric_difference()
print("Symmetric Difference:", a.symmetric_difference(b))    # Symmetric Difference: {1, 2, 4, 5}

# 11. issubset() - Checks subset
x = {1, 2}
y = {1, 2, 3, 4}
print("Subset:", x.issubset(y))                   # Subset: True

# 12. issuperset() - Checks superset
print("Superset:", y.issuperset(x))               # Superset: True

# 13. isdisjoint() - Checks no common elements
print("Disjoint:", a.isdisjoint({6, 7}))          # Disjoint: True

# 14. clear() - Removes all elements
fruits.clear()
print("Clear:", fruits)                           # Clear: set()
