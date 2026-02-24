import random

def find_occurrences():
    
    random_integers = [random.randint(1, 50) for _ in range(20)]
    print(f"Generated list: {random_integers}")

    
    try:
        user_number = int(input("Enter a number to find its occurrences: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

        occurrences = []
    for index, number in enumerate(random_integers):
        if number == user_number:
            occurrences.append(index)

    if occurrences:
        print(f"The number {user_number} appears at the following positions (0-indexed):")
        
        for pos in occurrences:
            print(f"* {pos}")
    else:
        print(f"The number {user_number} was not found in the list.")

if __name__ == "__main__":
    find_occurrences()
