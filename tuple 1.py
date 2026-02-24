original_tuple = (10, 20, 30, 40, 50)
element_to_remove_index = 2


new_tuple = original_tuple[:element_to_remove_index] + original_tuple[element_to_remove_index+1:]

print(new_tuple)

