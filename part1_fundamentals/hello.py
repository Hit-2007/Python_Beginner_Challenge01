"""
Initial setup task: Hello Python
Run with: python hello.py
"""

print("=" * 50)
print("WELCOME TO PYTHON!")
print("=" * 50)

# Replace these details with your own information.
name = input("Enter your name: ").strip()
branch = input("Enter your branch: ").strip()
year = input("Enter your year of study: ").strip()
introduction = input("Write a short introduction about yourself: ").strip()

print("\n--- Student Introduction ---")
print(f"Name: {name or 'Not provided'}")
print(f"Branch: {branch or 'Not provided'}")
print(f"Year: {year or 'Not provided'}")
print(f"Introduction: {introduction or 'Not provided'}")

print("\nHello, Python! Your setup is working.")
