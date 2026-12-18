"""
Topic 7: File handling and error handling

The demonstration file is created in the same folder as this script.
"""

from pathlib import Path

DATA_FILE = Path(__file__).with_name("python_practice.txt")

print("\n--- Task 1: Write Text to a File and Read It Back ---")
try:
    message = "Python file handling practice.\nFiles can store information for later use."
    DATA_FILE.write_text(message, encoding="utf-8")
    print("Text written successfully.")
    print("\nContents read from file:")
    print(DATA_FILE.read_text(encoding="utf-8"))
except OSError as error:
    print(f"File operation failed: {error}")

print("\n--- Task 2: Save and Display a Student's Name and Marks ---")
try:
    name = input("Enter student's name: ").strip()
    marks = float(input("Enter student's marks: "))
    if not name:
        print("Name cannot be empty.")
    elif not 0 <= marks <= 100:
        print("Marks must be between 0 and 100.")
    else:
        student_file = Path(__file__).with_name("student_record.txt")
        student_file.write_text(
            f"Student name: {name}\nMarks: {marks:g}\n",
            encoding="utf-8"
        )
        print("\nSaved student data:")
        print(student_file.read_text(encoding="utf-8"))
except ValueError:
    print("Invalid marks. Please enter a number.")
except OSError as error:
    print(f"Could not save or read the student file: {error}")

print("\n--- Task 3: Handle Invalid Numeric Input ---")
try:
    user_number = float(input("Enter a number: "))
    print(f"You entered: {user_number:g}")
except ValueError:
    print("That was not a valid number. The program continues safely.")

print("\n--- Task 4: Handle a Missing or Empty Data File ---")
try:
    optional_file = Path(__file__).with_name("optional_data.txt")
    if not optional_file.exists():
        print("The data file does not exist yet. Creating an empty file.")
        optional_file.touch()
    content = optional_file.read_text(encoding="utf-8")
    if not content.strip():
        print("The data file is empty.")
    else:
        print("Data file contents:")
        print(content)
except OSError as error:
    print(f"Could not access the data file: {error}")
