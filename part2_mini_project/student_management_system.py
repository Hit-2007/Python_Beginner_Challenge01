"""
Student Management System
A menu-driven beginner project using functions, JSON file storage,
input validation and exception handling.

Each student record contains a name, roll number and five subject marks.
The JSON file is stored beside this Python script.
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.json")
NUMBER_OF_SUBJECTS = 5


def load_students():
    """Load student records. Return an empty list for a missing/empty file."""
    if not DATA_FILE.exists():
        return []

    try:
        content = DATA_FILE.read_text(encoding="utf-8")
        if not content.strip():
            return []

        students = json.loads(content)
        if not isinstance(students, list):
            print("Warning: The data file format is incorrect. Starting with no records.")
            return []

        # Keep only records with the expected fields and valid basic structure.
        valid_students = []
        for student in students:
            if (
                isinstance(student, dict)
                and isinstance(student.get("name"), str)
                and isinstance(student.get("roll_number"), str)
                and isinstance(student.get("marks"), list)
            ):
                valid_students.append(student)
        return valid_students

    except json.JSONDecodeError:
        print("Warning: students.json contains invalid JSON. Starting with no records.")
        return []
    except OSError as error:
        print(f"Could not read student data: {error}")
        return []


def save_students(students):
    """Save all records to the JSON data file."""
    try:
        DATA_FILE.write_text(
            json.dumps(students, indent=4, ensure_ascii=False),
            encoding="utf-8"
        )
        return True
    except OSError as error:
        print(f"Could not save student data: {error}")
        return False


def find_student(students, roll_number):
    """Find and return a student by roll number, or None if not found."""
    for student in students:
        if student["roll_number"].casefold() == roll_number.casefold():
            return student
    return None


def get_non_empty_text(prompt):
    """Ask until the user enters non-empty text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def get_marks():
    """Collect five marks, each between 0 and 100."""
    marks = []
    print(f"Enter marks for {NUMBER_OF_SUBJECTS} subjects (0 to 100).")

    for index in range(1, NUMBER_OF_SUBJECTS + 1):
        while True:
            try:
                mark = float(input(f"Subject {index} marks: "))
                if not 0 <= mark <= 100:
                    print("Marks must be between 0 and 100.")
                    continue
                marks.append(mark)
                break
            except ValueError:
                print("Invalid input. Please enter marks as a number.")

    return marks


def add_student(students):
    """Collect student details and save a new record."""
    print("\n--- Add Student ---")
    name = get_non_empty_text("Enter student name: ")
    roll_number = get_non_empty_text("Enter roll number: ")

    if find_student(students, roll_number) is not None:
        print("A student with this roll number already exists.")
        return

    marks = get_marks()
    student = {
        "name": name,
        "roll_number": roll_number,
        "marks": marks
    }

    students.append(student)
    if save_students(students):
        print(f"Student '{name}' added and saved successfully.")
    else:
        # Avoid showing an unsaved record as successfully stored.
        students.pop()
        print("Student could not be saved. Please try again.")


def view_students(students):
    """Display all saved student records."""
    print("\n--- View All Students ---")
    if not students:
        print("No student records found. Add a student first.")
        return

    for index, student in enumerate(students, start=1):
        marks = student.get("marks", [])
        print(f"\nStudent {index}")
        print(f"Name: {student['name']}")
        print(f"Roll number: {student['roll_number']}")
        print("Marks: " + (", ".join(f"{mark:g}" for mark in marks)
                            if marks else "No marks available"))
        if marks:
            try:
                numeric_marks = [float(mark) for mark in marks]
                print(f"Average: {sum(numeric_marks) / len(numeric_marks):.2f}")
            except (TypeError, ValueError):
                print("Average: Not available (invalid marks in data file)")


def search_student(students):
    """Search for and display a student using their roll number."""
    print("\n--- Search Student by Roll Number ---")
    roll_number = get_non_empty_text("Enter roll number to search: ")
    student = find_student(students, roll_number)

    if student is None:
        print("No student found with that roll number.")
        return

    print("\nStudent found:")
    print(f"Name: {student['name']}")
    print(f"Roll number: {student['roll_number']}")
    marks = student.get("marks", [])
    print("Marks: " + (", ".join(str(mark) for mark in marks) if marks else "No marks"))
    try:
        numeric_marks = [float(mark) for mark in marks]
        if numeric_marks:
            print(f"Average marks: {sum(numeric_marks) / len(numeric_marks):.2f}")
    except (TypeError, ValueError):
        print("Average marks: Not available (invalid marks in data file)")


def calculate_average(students):
    """Calculate the average marks for a selected student."""
    print("\n--- Calculate Average Marks ---")
    if not students:
        print("No student records available.")
        return

    roll_number = get_non_empty_text("Enter the student's roll number: ")
    student = find_student(students, roll_number)

    if student is None:
        print("No student found with that roll number.")
        return

    try:
        marks = [float(mark) for mark in student.get("marks", [])]
        if not marks:
            print("No marks are available for this student.")
            return
        average = sum(marks) / len(marks)
        print(f"Student: {student['name']}")
        print(f"Roll number: {student['roll_number']}")
        print(f"Average marks: {average:.2f} / 100")
    except (TypeError, ValueError):
        print("The saved marks contain invalid data, so the average cannot be calculated.")


def display_menu():
    """Print the main menu."""
    print("\n" + "=" * 42)
    print("       STUDENT MANAGEMENT SYSTEM")
    print("=" * 42)
    print("1. Add student")
    print("2. View all students")
    print("3. Search student by roll number")
    print("4. Calculate average marks")
    print("5. Exit")
    print("=" * 42)


def main():
    """Run the menu until the user chooses Exit."""
    students = load_students()
    print("Welcome! Student records are stored in students.json.")

    while True:
        display_menu()
        try:
            choice = int(input("Enter your choice (1-5): "))
        except ValueError:
            print("Invalid choice. Please enter a number from 1 to 5.")
            continue

        if choice == 1:
            add_student(students)
        elif choice == 2:
            view_students(students)
        elif choice == 3:
            search_student(students)
        elif choice == 4:
            calculate_average(students)
        elif choice == 5:
            print("Thank you for using the Student Management System. Goodbye!")
            break
        else:
            print("Invalid menu option. Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
