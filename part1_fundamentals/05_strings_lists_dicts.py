"""
Topic 5: Strings, lists and dictionaries
"""

print("\n--- Task 1: Five Subject Names in a List ---")
subjects = ["Mathematics", "Physics", "Chemistry", "Computer Science", "English"]
for subject in subjects:
    print(subject)

print("\n--- Task 2: Total, Average, Highest and Lowest of Five Marks ---")
marks = []
try:
    for index in range(1, 6):
        mark = float(input(f"Enter marks for subject {index}: "))
        if not 0 <= mark <= 100:
            raise ValueError("Marks must be between 0 and 100.")
        marks.append(mark)

    print(f"Total: {sum(marks):g}")
    print(f"Average: {sum(marks) / len(marks):.2f}")
    print(f"Highest: {max(marks):g}")
    print(f"Lowest: {min(marks):g}")
except ValueError as error:
    print(f"Invalid marks: {error}")

print("\n--- Task 3: Student Dictionary ---")
student = {
    "name": "Alex",
    "roll_number": "101",
    "marks": [85, 90, 78, 88, 92]
}
print(f"Name: {student['name']}")
print(f"Roll number: {student['roll_number']}")
print(f"Marks: {student['marks']}")

print("\n--- Task 4: Search for a Name in a List ---")
names = ["Aarav", "Diya", "Kabir", "Meera", "Rohan"]
search_name = input("Enter a name to search: ").strip()
if search_name.casefold() in [name.casefold() for name in names]:
    print(f"{search_name} exists in the list.")
else:
    print(f"{search_name} was not found in the list.")

print("\n--- Task 5: Character Frequency in a String ---")
text = input("Enter a string: ")
character_counts = {}
for character in text:
    character_counts[character] = character_counts.get(character, 0) + 1

print("Character frequencies:")
for character, count in character_counts.items():
    display_character = "[space]" if character == " " else character
    print(f"{display_character}: {count}")
