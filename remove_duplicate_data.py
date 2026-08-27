# Set and Duplicate Data Practice

# Original list
numbers = [10, 20, 30, 20, 40, 10, 50, 30, 60]

# Print the original list
print("Original list:", numbers)

# Convert the list into a set
unique_numbers = set(numbers)

# Print the set
print("Set after removing duplicates:", unique_numbers)

# Convert the set back into a list
unique_number_list = list(unique_numbers)

print("List after removing duplicates:", unique_number_list)

# Count original elements
original_count = len(numbers)
print("Number of original elements:", original_count)

# Count unique elements
unique_count = len(unique_numbers)
print("Number of unique elements:", unique_count)


# ------------------------------------------------
# Another example: Duplicate student names
# ------------------------------------------------

students = [
    "Rahul",
    "Priya",
    "Amit",
    "Rahul",
    "Sneha",
    "Priya",
    "Amit",
    "Neha"
]

# Print original student list
print("\nOriginal student names:", students)

# Convert student list to set
unique_students = set(students)

# Print unique names
print("Unique student names:", unique_students)

# Convert set back to list
unique_student_list = list(unique_students)

print("Unique student list:", unique_student_list)

# Count students
print("Total student entries:", len(students))
print("Number of unique students:", len(unique_students))