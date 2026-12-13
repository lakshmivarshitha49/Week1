# Creating a tuple
fruits = ("apple", "banana", "cherry", "apple")

print("Original Tuple:", fruits)                       # Original Tuple: ('apple', 'banana', 'cherry', 'apple')

# 1. Accessing elements
print("First Element:", fruits[0])                     # First Element: apple

# 2. Accessing last element
print("Last Element:", fruits[-1])                     # Last Element: apple

# 3. Slicing
print("Slicing:", fruits[1:3])                         # Slicing: ('banana', 'cherry')

# 4. Length
print("Length:", len(fruits))                         # Length: 4

# 5. Count - Counts repeated elements
print("Count:", fruits.count("apple"))                # Count: 2

# 6. Index - Returns the position
print("Index:", fruits.index("banana"))               # Index: 1

# 7. Membership
print("Is apple present?", "apple" in fruits)        # Is apple present? True

# 8. Concatenation
new_fruits = fruits + ("mango", "orange")
print("Concatenation:", new_fruits)                 # Concatenation: ('apple', 'banana', 'cherry', 'apple', 'mango', 'orange')

# 9. Repetition
print("Repetition:", fruits * 2)                    # Repetition: ('apple', 'banana', 'cherry', 'apple', 'apple', 'banana', 'cherry', 'apple')

# 10. Maximum and Minimum
numbers = (10, 20, 30, 40, 50)
print("Maximum:", max(numbers))                     # Maximum: 50
print("Minimum:", min(numbers))                       Minimum: 10

# 11. Sum
print("Sum:", sum(numbers))                        # Sum: 150 

# 12. Converting tuple into list
list1 = list(fruits)
print("Tuple to List:", list1)                    # Tuple to List: ['apple', 'banana', 'cherry', 'apple']

# 13. Converting list into tuple
tuple1 = tuple(list1)
print("List to Tuple:", tuple1)                  # List to Tuple: ('apple', 'banana', 'cherry', 'apple')
