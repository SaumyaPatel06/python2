import random


random_list_with_duplicates = []
for _ in range(50):
    
    number = random.randint(1, 30) 
    random_list_with_duplicates.append(number)

print(f"List with duplicates (length {len(random_list_with_duplicates)}):")
print(random_list_with_duplicates)


unique_numbers_list = list(set(random_list_with_duplicates))

print(f"\nList without duplicates (length {len(unique_numbers_list)}):")
print(unique_numbers_list)
