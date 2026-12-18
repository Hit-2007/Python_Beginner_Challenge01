"""
Topic 3: Conditional statements
"""

print("\n--- Task 1: Even or Odd ---")
try:
    number = int(input("Enter an integer: "))
    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")
except ValueError:
    print("Please enter a valid integer.")

print("\n--- Task 2: Grade Calculator ---")
print("Grade ranges: A = 90-100, B = 80-89, C = 70-79, D = 60-69, F = below 60")
try:
    marks = float(input("Enter marks out of 100: "))
    if not 0 <= marks <= 100:
        print("Marks must be between 0 and 100.")
    elif marks >= 90:
        print("Grade: A")
    elif marks >= 80:
        print("Grade: B")
    elif marks >= 70:
        print("Grade: C")
    elif marks >= 60:
        print("Grade: D")
    else:
        print("Grade: F")
except ValueError:
    print("Please enter valid numeric marks.")

print("\n--- Task 3: Leap Year Checker ---")
try:
    year = int(input("Enter a year: "))
    if year <= 0:
        print("Please enter a positive year.")
    elif year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")
except ValueError:
    print("Please enter a valid whole-number year.")

print("\n--- Task 4: Simple Calculator ---")
try:
    first = float(input("Enter the first number: "))
    operator = input("Enter an operation (+, -, *, /): ").strip()
    second = float(input("Enter the second number: "))

    if operator == "+":
        result = first + second
        print(f"Result: {result:g}")
    elif operator == "-":
        result = first - second
        print(f"Result: {result:g}")
    elif operator == "*":
        result = first * second
        print(f"Result: {result:g}")
    elif operator == "/":
        if second == 0:
            print("Cannot divide by zero.")
        else:
            print(f"Result: {first / second:g}")
    else:
        print("Invalid operator. Choose +, -, * or /.")
except ValueError:
    print("Please enter valid numeric values.")
