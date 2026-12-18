"""
Topic 1: Getting started, output and variables
"""

print("\n--- Task 1: Student Variables ---")
student_name = "Alex"
roll_number = "101"
age = 19
cgpa = 8.5

print(f"Name: {student_name}")
print(f"Roll number: {roll_number}")
print(f"Age: {age}")
print(f"CGPA: {cgpa}")

print("\n--- Task 2: Arithmetic Operations on Two Numbers ---")
try:
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))

    print(f"Sum: {first + second:g}")
    print(f"Difference: {first - second:g}")
    print(f"Product: {first * second:g}")

    if second == 0:
        print("Quotient: Cannot divide by zero.")
    else:
        print(f"Quotient: {first / second:g}")
except ValueError:
    print("Please enter valid numeric values.")
