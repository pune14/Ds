"""
Practical 1
Aim: To understand the concept of recursion and implement recursive functions in Python

==================== ALGORITHMS ====================

Factorial Using Recursion
  1. Start.
  2. Read an integer n.
  3. If n == 0 or n == 1, return 1.
  4. Otherwise, return n * factorial(n-1).
  5. Display the factorial.
  6. Stop.

Fibonacci Series Using Recursion
  1. Start.
  2. Read the number of terms n.
  3. Define a recursive function fibonacci(n).
  4. If n == 0, return 0.
  5. If n == 1, return 1.
  6. Otherwise, return fibonacci(n-1) + fibonacci(n-2).
  7. Call the function for each term from 0 to n-1.
  8. Display the Fibonacci series.
  9. Stop.

Power of a Number Using Recursion
  1. Start.
  2. Read the base x.
  3. Read the exponent n.
  4. If n == 0, return 1.
  5. Otherwise, return x * power(x, n-1).
  6. Display the result.
  7. Stop.
"""

# ---------- Factorial Using Recursion ----------
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

n = int(input("Enter a number: "))
if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print("Factorial of", n, "is:", factorial(n))


# ---------- Fibonacci Series Using Recursion ----------
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

n = int(input("Enter the number of terms: "))
if n <= 0:
    print("Please enter a positive number.")
else:
    print("Fibonacci Series:")
    for i in range(n):
        print(fibonacci(i), end=" ")
    print()


# ---------- Power of a Number Using Recursion ----------
def power(x, n):
    if n == 0:
        return 1
    else:
        return x * power(x, n - 1)

x = float(input("Enter the base: "))
n = int(input("Enter the exponent: "))
if n < 0:
    print("Please enter a non-negative exponent.")
else:
    print(x, "^", n, "=", power(x, n))
