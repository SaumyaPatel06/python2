import random

# Generate 30 random numbers between -100 and 100
numbers = [random.randint(-100, 100) for _ in range(30)]

# Create list of positive numbers
positive_numbers = [num for num in numbers if num > 0]

# Create list of negative numbers
negative_numbers = [num for num in numbers if num < 0]

# Print results
print("All Numbers:")
print(numbers)

print("\nPositive Numbers:")
print(positive_numbers)

print("\nNegative Numbers:")
print(negative_numbers)
