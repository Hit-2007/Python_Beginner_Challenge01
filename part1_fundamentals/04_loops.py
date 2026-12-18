"""
Topic 4: Loops
"""

print("\n--- Task 1: Numbers from 1 to 100 ---")
for number in range(1, 101):
    print(number, end=" ")
print()

print("\n--- Task 2: Multiplication Table ---")
try:
    number = int(input("Enter a number for its multiplication table: "))
    for multiplier in range(1, 11):
        print(f"{number} x {multiplier} = {number * multiplier}")
except ValueError:
    print("Please enter a valid integer.")

print("\n--- Task 3: Sum of Numbers from 1 to N ---")
try:
    n = int(input("Enter a positive integer N: "))
    if n < 1:
        print("N must be at least 1.")
    else:
        total = 0
        for number in range(1, n + 1):
            total += number
        print(f"Sum from 1 to {n}: {total}")
except ValueError:
    print("Please enter a valid integer.")

print("\n--- Task 4: Count Vowels in a Word ---")
word = input("Enter a word: ")
vowel_count = 0
for character in word.lower():
    if character in "aeiou":
        vowel_count += 1
print(f"Number of vowels: {vowel_count}")

print("\n--- Task 5: Prime Numbers Between 1 and 100 ---")
for candidate in range(2, 101):
    is_prime = True
    for divisor in range(2, int(candidate ** 0.5) + 1):
        if candidate % divisor == 0:
            is_prime = False
            break
    if is_prime:
        print(candidate, end=" ")
print()
