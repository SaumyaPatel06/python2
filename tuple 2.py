# The original tuple
original_tuple = ("apple", "banana", "cherry")
print(f"Original tuple: {original_tuple}")

# 1. Convert the tuple to a list
temp_list = list(original_tuple)
print(f"Converted to list: {temp_list}")

# 2. Modify the desired element in the list (e.g., change "banana" to "grape")
temp_list[1] = "grape"
print(f"List after modification: {temp_list}")

# 3. Convert the list back to a new tuple
new_tuple = tuple(temp_list)
print(f"New tuple: {new_tuple}")

# Verify the original tuple remains unchanged
print(f"Original tuple (unchanged): {original_tuple}")
