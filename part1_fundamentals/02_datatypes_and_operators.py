"""
Topic 2: Data types and operators
"""

print("\n--- Task 1: Examples of Basic Data Types ---")
integer_value = 25
float_value = 3.14
string_value = "Python"
boolean_value = True

print(f"Integer: {integer_value} ({type(integer_value).__name__})")
print(f"Float: {float_value} ({type(float_value).__name__})")
print(f"String: {string_value} ({type(string_value).__name__})")
print(f"Boolean: {boolean_value} ({type(boolean_value).__name__})")

print("\n--- Task 2: Celsius to Fahrenheit ---")
try:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius:g}°C = {fahrenheit:.2f}°F")
except ValueError:
    print("Please enter a valid temperature.")

print("\n--- Task 3: Rectangle Area and Perimeter ---")
try:
    length = float(input("Enter rectangle length: "))
    width = float(input("Enter rectangle width: "))
    if length < 0 or width < 0:
        print("Length and width cannot be negative.")
    else:
        area = length * width
        perimeter = 2 * (length + width)
        print(f"Area: {area:g}")
        print(f"Perimeter: {perimeter:g}")
except ValueError:
    print("Please enter valid numeric dimensions.")

print("\n--- Task 4: Comparison and Logical Operators ---")
a = 10
b = 5
print(f"a = {a}, b = {b}")
print(f"a == b: {a == b}")
print(f"a != b: {a != b}")
print(f"a > b: {a > b}")
print(f"a < b: {a < b}")
print(f"a >= b: {a >= b}")
print(f"a <= b: {a <= b}")
print(f"(a > b) and (b > 0): {(a > b) and (b > 0)}")
print(f"(a < b) or (b > 0): {(a < b) or (b > 0)}")
print(f"not (a == b): {not (a == b)}")
