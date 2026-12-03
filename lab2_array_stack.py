"""
Practical 2
Aim: Array operations and Stack implementation using Array

==================== ALGORITHMS ====================

Algorithm for Array Traversal
  Step 1: Start.
  Step 2: Read the array arr.
  Step 3: Repeat for i = 0 to len(arr) - 1.
  Step 4: Display arr[i].
  Step 5: Stop.

Algorithm for Array Insertion
  Step 1: Start.
  Step 2: Read the element to be inserted.
  Step 3: Read the position where the element is to be inserted.
  Step 4: Check whether the position is valid (0 <= position <= len(arr)).
  Step 5: If the position is invalid, display "Invalid position" and stop the insertion operation.
  Step 6: Add one extra space to the array.
  Step 7: Shift all elements from the last position up to the insertion position one position to the right.
  Step 8: Insert the new element at the given position.
  Step 9: Display "Element inserted successfully."
  Step 10: Stop.

Algorithm for Array Deletion
  Step 1: Start.
  Step 2: Read the position of the element to be deleted.
  Step 3: Check whether the position is valid (0 <= position < len(arr)).
  Step 4: If the position is invalid, display "Invalid position" and stop the deletion operation.
  Step 5: Shift all elements after the given position one position to the left.
  Step 6: Remove the last element from the array.
  Step 7: Display "Element deleted successfully."
  Step 8: Stop.

Algorithm for Array Display
  Step 1: Start.
  Step 2: Read the array arr.
  Step 3: Traverse the array from the first element to the last element.
  Step 4: Display each element of the array.
  Step 5: Stop.

---------- Stack Implementation using Array ----------

Algorithm PUSH(STACK, TOP, MAX, ITEM)   [Insert an element into the stack]
  1. Start.
  2. Check if TOP == MAX - 1.
  3. If yes, display "Stack Overflow" and go to Step 7.
  4. Otherwise, increment TOP by 1.
  5. Set STACK[TOP] = ITEM.
  6. Display "Element inserted successfully".
  7. Stop.

Algorithm POP(STACK, TOP)   [Remove the top element from the stack]
  1. Start.
  2. Check if TOP == -1.
  3. If yes, display "Stack Underflow" and go to Step 7.
  4. Store STACK[TOP] in ITEM.
  5. Decrement TOP by 1.
  6. Display the deleted element ITEM.
  7. Stop.

Algorithm PEEK(STACK, TOP)   [View the top element without removing it]
  1. Start.
  2. Check if TOP == -1.
  3. If yes, display "Stack is empty" and go to Step 6.
  4. Display STACK[TOP] as the top element.
  5. Do not modify TOP.
  6. Stop.

Algorithm DISPLAY(STACK, TOP)   [Display all elements of the stack]
  1. Start.
  2. Check if TOP == -1.
  3. If yes, display "Stack is empty" and go to Step 7.
  4. Set i = TOP.
  5. Repeat while i >= 0:
  6.    Display STACK[i].
  7.    Decrement i by 1.   (Continue until i < 0.)
  8. Stop.
"""

# ==================== PART A: ARRAY OPERATIONS ====================
def array_operations():
    arr = [10, 20, 30, 40, 50]

    while True:
        print("\n===== ARRAY OPERATIONS =====")
        print("1. Traversal")
        print("2. Insertion")
        print("3. Deletion")
        print("4. Display")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                # Traversal
                print("Array elements:")
                for i in range(len(arr)):
                    print(arr[i], end=" ")
                print()

            case 2:
                # Insertion
                element = int(input("Enter element to insert: "))
                position = int(input("Enter position: "))
                if position < 0 or position > len(arr):
                    print("Invalid position")
                else:
                    # Add extra space
                    arr.append(0)
                    # Shift elements to the right
                    for i in range(len(arr) - 1, position, -1):
                        arr[i] = arr[i - 1]
                    # Insert new element
                    arr[position] = element
                    print("Element inserted successfully.")

            case 3:
                # Deletion
                position = int(input("Enter position to delete: "))
                if position < 0 or position >= len(arr):
                    print("Invalid position")
                else:
                    # Shift elements to the left
                    for i in range(position, len(arr) - 1):
                        arr[i] = arr[i + 1]
                    # Remove the last element manually
                    arr = arr[:len(arr) - 1]
                    print("Element deleted successfully.")

            case 4:
                # Display
                print("Array:", arr)

            case 5:
                print("Program terminated.")
                break

            case _:
                print("Invalid choice.")


# ==================== PART B: STACK USING ARRAY ====================
MAX = 5
stack = [None] * MAX
top = -1

# Function for PUSH operation
def push(stack, top, max_size, item):
    if top == max_size - 1:
        print("Stack Overflow")
    else:
        top = top + 1
        stack[top] = item
        print("Element inserted successfully")
    return top

# Function for POP operation
def pop(stack, top):
    if top == -1:
        print("Stack Underflow")
    else:
        item = stack[top]
        stack[top] = None
        top = top - 1
        print("Deleted element:", item)
    return top

# Function for PEEK operation
def peek(stack, top):
    if top == -1:
        print("Stack is empty")
    else:
        print("Top element:", stack[top])

# Function for DISPLAY operation
def display(stack, top):
    if top == -1:
        print("Stack is empty")
    else:
        print("Stack elements:")
        i = top
        while i >= 0:
            print(stack[i])
            i = i - 1

def stack_menu():
    global top
    while True:
        print("\n----- STACK MENU -----")
        print("1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Display")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                item = int(input("Enter element to insert: "))
                top = push(stack, top, MAX, item)
            case 2:
                top = pop(stack, top)
            case 3:
                peek(stack, top)
            case 4:
                display(stack, top)
            case 5:
                print("Program terminated.")
                break
            case _:
                print("Invalid choice! Please try again.")


# ==================== MAIN ====================
if __name__ == "__main__":
    array_operations()
    stack_menu()
