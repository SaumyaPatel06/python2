import random


odd_integers = [random.randrange(1, 100, 2) for _ in range(5)] 
print(f"Created list of 5 random odd integers: {odd_integers}")

even_integers = [random.randrange(2, 101, 2) for _ in range(4)] 
print(f"Created list of 4 random even integers: {even_integers}")


print(f"Replacing the third element of the odd integers list with the even integers list...")
odd_integers[2] = even_integers
print(f"List after replacement: {odd_integers}")


print(f"Flattening the list...")

flattened_list = []
for item in odd_integers:
    if isinstance(item, list):
        flattened_list.extend(item)
    else:
        flattened_list.append(item)
print(f"Flattened list: {flattened_list}")


print(f"Sorting the flattened list...")
flattened_list.sort()
print(f"Sorted list: {flattened_list}")


