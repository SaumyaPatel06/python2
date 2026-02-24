def create_queue():
    """Initializes and returns an empty queue."""
    queue = []
    return queue

def enqueue(queue, item):
    """Adds an item to the rear of the queue."""
    queue.append(item)
    print(f"\nAdded '{item}' to the queue.")

def dequeue(queue):
    """Removes and returns the item from the front of the queue."""
    if not is_empty(queue):
        item = queue.pop(0)
        print(f"\nRemoved '{item}' from the queue.")
        return item
    else:
        print("\nError: The queue is empty. Cannot dequeue.")
        return None

def peek(queue):
    """Returns the item at the front of the queue without removing it."""
    if not is_empty(queue):
        item = queue[0]
        print(f"\nThe front item is: '{item}'")
        return item
    else:
        print("\nError: The queue is empty. Cannot peek.")
        return None

def is_empty(queue):
    """Checks if the queue is empty."""
    return len(queue) == 0

def display(queue):
    """Displays all items in the queue."""
    if not is_empty(queue):
        print("\nCurrent queue elements: ", queue)
    else:
        print("\nThe queue is currently empty.")

def menu():
    """Displays the interactive menu options."""
    print("\n--- Queue Implementation Menu ---")
    print("1. Enqueue (Add element)")
    print("2. Dequeue (Remove element)")
    print("3. Peek (View front element)")
    print("4. Display Queue")
    print("5. Exit")
    print("---------------------------------")

# Main program loop
if __name__ == "__main__":
    q = create_queue()
    while True:
        menu()
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            item = input("Enter the element to add: ")
            enqueue(q, item)
        elif choice == '2':
            dequeue(q)
        elif choice == '3':
            peek(q)
        elif choice == '4':
            display(q)
        elif choice == '5':
            print("Exiting program. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 5.")
