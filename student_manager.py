
"""Student Management System - Lab 2.

This program stores student records, calculates averages,
assigns grade bands and saves student information in a JSON file.

Features:
- Load and save student records
- Generate unique student IDs
- Calculate student averages
- Assign grade bands
- Add new students
- Calculate the class average

Run:
    python student_manager.py
"""

import json
from datetime import date
from pathlib import Path
from statistics import mean


# Location where student records will be stored.
DATA_FILE = Path(__file__).resolve().parent / "data" / "students.json"


def load_students(path: Path) -> list[dict]:
    """Load student records from JSON, or return an empty list."""

    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []


def save_students(path: Path, students: list[dict]) -> None:
    """Save all student records to a JSON file."""

    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=2)


def next_id(students: list[dict]) -> int:
    """Return the next available unique student ID."""

    return max(
        (student["id"] for student in students),
        default=0
    ) + 1


def average(marks: dict[str, int]) -> float | None:
    """Calculate the average mark, or return None if there are no marks."""

    if not marks:
        return None

    return round(mean(marks.values()), 1)


def grade_band(mark: float | None) -> str:
    """Return the grade band based on the average mark."""

    if mark is None:
        return "No marks"

    if mark >= 70:
        return "Distinction"

    if mark >= 60:
        return "Merit"

    if mark >= 50:
        return "Pass"

    return "Fail"


def describe_start(start_date: str, today: date) -> str:
    """Return how long ago the course started, or how soon it starts."""

    days = (date.fromisoformat(start_date) - today).days

    # Positive days mean the course start date is in the future.
    if days > 0:
        return f"starts in {days} days"

    return f"{-days / 365.25:.1f} years"


def show_students(students: list[dict], today: date) -> None:
    """Display student records in a formatted table."""

    if not students:
        print("No students to show.")
        return

    print(
        f"{'ID':<4}{'Name':<20}{'Course':<22}"
        f"{'Status':<10}{'Average':<9}"
        f"{'Grade':<13}{'Studying for'}"
    )

    for student in students:
        mark = average(student["marks"])

        shown = "-" if mark is None else mark

        print(
            f"{student['id']:<4}{student['name']:<20}"
            f"{student['course']:<22}{student['status']:<10}"
            f"{shown:<9}{grade_band(mark):<13}"
            f"{describe_start(student['start_date'], today)}"
        )


def create_student(students: list[dict]) -> dict:
    """Ask for student details and return a new student dictionary."""

    return {
        "id": next_id(students),
        "name": input("Name: "),
        "email": input("Email: "),
        "course": input("Course: "),
        "start_date": input("Start date (YYYY-MM-DD): "),
        "phone": input("Phone number: "),
        "status": "Applied",
        "marks": {},
    }


def class_average(students: list[dict]) -> float | None:
    """Calculate the class average, ignoring students without marks."""

    student_averages = []

    for student in students:
        mark = average(student["marks"])

        if mark is not None:
            student_averages.append(mark)

    if not student_averages:
        return None

    return round(mean(student_averages), 1)


def main() -> None:
    """Load students, display records, add a student and save changes."""

    today = date.today()

    students = load_students(DATA_FILE)

    show_students(students, today)

    class_mark = class_average(students)

    if class_mark is None:
        print("\nClass average: No marks available")
    else:
        print(f"\nClass average: {class_mark}")

    answer = input("\nAdd a student? (yes/no): ")

    if answer.strip().lower() == "yes":

        student = create_student(students)

        students.append(student)

        save_students(DATA_FILE, students)

        print(
            f"\nAdded {student['name']} "
            f"with ID {student['id']}."
        )

        show_students(students, today)


if __name__ == "__main__":
    main()
