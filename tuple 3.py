my_tuple = (1, 2, 3, 4, 5)
index_to_remove = 2 

new_tuple = my_tuple[:index_to_remove] + my_tuple[index_to_remove+1:]

print(f"Original tuple: {my_tuple}")
print(f"New tuple: {new_tuple}")
