"""
Topic 6: Functions
"""

def largest_of_three(first, second, third):
    """Return the largest of three numbers."""
    return max(first, second, third)


def is_prime(number):
    """Return True if number is prime, otherwise False."""
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def average_marks(marks):
    """Return the average of a non-empty list of marks."""
    if not marks:
        raise ValueError("The marks list cannot be empty.")
    return sum(marks) / len(marks)


def add(first, second):
    return first + second


def subtract(first, second):
    return first - second


def multiply(first, second):
    return first * second


def divide(first, second):
    if second == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return first / second


print("\n--- Task 1: Largest of Three Numbers ---")
try:
    values = [float(input(f"Enter number {index}: ")) for index in range(1, 4)]
    print(f"Largest number: {largest_of_three(*values):g}")
except ValueError:
    print("Please enter valid numbers.")

print("\n--- Task 2: Prime Number Function ---")
try:
    number = int(input("Enter an integer to check: "))
    print(f"{number} is {'a prime number' if is_prime(number) else 'not a prime number'}.")
except ValueError:
    print("Please enter a valid integer.")

print("\n--- Task 3: Average Marks Function ---")
try:
    marks = [float(input(f"Enter mark {index}: ")) for index in range(1, 6)]
    if any(mark < 0 or mark > 100 for mark in marks):
        print("Each mark must be between 0 and 100.")
    else:
        print(f"Average marks: {average_marks(marks):.2f}")
except ValueError:
    print("Please enter valid numeric marks.")

print("\n--- Task 4: Calculator Using Separate Functions ---")
try:
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))
    operation = input("Choose +, -, * or /: ").strip()

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide
    }

    if operation not in operations:
        print("Invalid operation.")
    else:
        try:
            print(f"Result: {operations[operation](first, second):g}")
        except ZeroDivisionError as error:
            print(error)
except ValueError:
    print("Please enter valid numeric values.")
