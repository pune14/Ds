"""
Practical 4
Aim: Implement a queue using array and perform enqueue, dequeue operations.

==================== ALGORITHMS (SIMPLE QUEUE) ====================

Algorithm: Enqueue(value)   [Insert an element at the rear of the queue]
  1. Start
  2. Check if REAR == MAX - 1.
  3. If true, display "Queue Overflow" and go to Step 7.
  4. If FRONT == -1, set FRONT = 0.
  5. Increment REAR by 1.
  6. Store value in QUEUE[REAR].
  7. Stop.

Algorithm: Dequeue()   [Remove an element from the front of the queue]
  1. Start
  2. Check if FRONT == -1 or FRONT > REAR.
  3. If true, display "Queue Underflow" and go to Step 7.
  4. Store QUEUE[FRONT] in value.
  5. Increment FRONT by 1.
  6. Display the deleted element value.
  7. Stop.

Algorithm: Peek()   [View the front element without removing it]
  1. Start
  2. Check if FRONT == -1 or FRONT > REAR.
  3. If true, display "Queue is Empty" and go to Step 6.
  4. Display QUEUE[FRONT].
  5. (no change to FRONT / REAR)
  6. Stop.

Algorithm: Display()   [Display all elements from front to rear]
  1. Start
  2. Check if FRONT == -1 or FRONT > REAR.
  3. If true, display "Queue is Empty" and go to Step 7.
  4. Set i = FRONT.
  5. Repeat Step 6 while i <= REAR.
  6. Display QUEUE[i] and increment i by 1.
  7. Stop.

==================== ALGORITHMS (CIRCULAR QUEUE) ====================

Algorithm: Enqueue(value)   [Insert an element into the circular queue]
  1. Start.
  2. If (REAR + 1) % MAX == FRONT, display "Queue Overflow" and stop.
  3. If FRONT == -1, set FRONT = 0 and REAR = 0.
  4. Otherwise, set REAR = (REAR + 1) % MAX.
  5. Set QUEUE[REAR] = VALUE.
  6. Stop.

Algorithm: Dequeue()   [Remove the front element from the circular queue]
  1. Start.
  2. If FRONT == -1, display "Queue Underflow" and stop.
  3. Store QUEUE[FRONT] in VALUE.
  4. If FRONT == REAR, set FRONT = -1 and REAR = -1.
  5. Otherwise, set FRONT = (FRONT + 1) % MAX.
  6. Display the deleted value.
  7. Stop.

Algorithm: Peek()   [Display the front element without removing it]
  1. Start.
  2. If FRONT == -1, display "Queue is Empty" and stop.
  3. Display QUEUE[FRONT].
  4. Stop.

Algorithm: Display()   [Display all elements, including circular wrap-around]
  1. Start.
  2. If FRONT == -1, display "Queue is Empty" and stop.
  3. Set i = FRONT.
  4. Repeat:
        - Display QUEUE[i].
        - If i == REAR, exit the loop.
        - Set i = (i + 1) % MAX.
  5. Stop.
"""

def simple_queue():
    # ==================== PROGRAM 1: SIMPLE QUEUE ====================
    MAX = 5
    queue = [None] * MAX
    front = -1
    rear = -1

    # Enqueue operation
    def enqueue(value):
        nonlocal front, rear
        if rear == MAX - 1:
            print("Queue Overflow")
            return
        if front == -1:
            front = 0
        rear = rear + 1
        queue[rear] = value
        print(value, "inserted into the queue.")

    # Dequeue operation
    def dequeue():
        nonlocal front, rear
        if front == -1 or front > rear:
            print("Queue Underflow")
            return
        value = queue[front]
        print(value, "deleted from the queue.")
        front = front + 1
        # Reset queue when it becomes empty
        if front > rear:
            front = -1
            rear = -1

    # Peek operation
    def peek():
        if front == -1 or front > rear:
            print("Queue is Empty")
            return
        print("Front element:", queue[front])

    # Display operation
    def display():
        if front == -1 or front > rear:
            print("Queue is Empty")
            return
        i = front
        print("Queue elements:", end=" ")
        while i <= rear:
            print(queue[i], end=" ")
            i = i + 1
        print()

    # Menu-driven program
    while True:
        print("\n--- QUEUE MENU ---")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Peek")
        print("4. Display")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            value = int(input("Enter value to insert: "))
            enqueue(value)
        elif choice == 2:
            dequeue()
        elif choice == 3:
            peek()
        elif choice == 4:
            display()
        elif choice == 5:
            print("Program terminated.")
            break
        else:
            print("Invalid choice. Please try again.")


def circular_queue():
    # ==================== PROGRAM 2: CIRCULAR QUEUE ====================
    MAX = 5
    queue = [None] * MAX
    front = -1
    rear = -1

    # Enqueue operation
    def enqueue(value):
        nonlocal front, rear
        # Check queue overflow
        if (rear + 1) % MAX == front:
            print("Queue Overflow")
            return
        # Insert the first element
        if front == -1:
            front = 0
            rear = 0
        else:
            rear = (rear + 1) % MAX
        queue[rear] = value
        print(value, "inserted into the queue.")

    # Dequeue operation
    def dequeue():
        nonlocal front, rear
        # Check queue underflow
        if front == -1:
            print("Queue Underflow")
            return
        value = queue[front]
        print(value, "deleted from the queue.")
        # If only one element exists
        if front == rear:
            front = -1
            rear = -1
        else:
            front = (front + 1) % MAX

    # Peek operation
    def peek():
        if front == -1:
            print("Queue is Empty")
        else:
            print("Front element:", queue[front])

    # Display operation
    def display():
        if front == -1:
            print("Queue is Empty")
            return
        print("Queue elements:", end=" ")
        i = front
        while True:
            print(queue[i], end=" ")
            if i == rear:
                break
            i = (i + 1) % MAX
        print()

    # Menu-driven program
    while True:
        print("\n--- CIRCULAR QUEUE MENU ---")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Peek")
        print("4. Display")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            value = int(input("Enter value to insert: "))
            enqueue(value)
        elif choice == "2":
            dequeue()
        elif choice == "3":
            peek()
        elif choice == "4":
            display()
        elif choice == "5":
            print("Program terminated.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    print("===== SIMPLE QUEUE =====")
    simple_queue()
    print("\n===== CIRCULAR QUEUE =====")
    circular_queue()
