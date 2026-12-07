
"""Student Management System. Lab 1 version.

A command-line application that keeps records of students,
including their course, status, start date and marks.

This program demonstrates:
- Lists and dictionaries
- Python docstrings and comments
- The datetime package
- The statistics package 
- Functions and formatted output

Run:
    python student_manager.py
"""

from datetime import date
from statistics import mean


# Store student records in a list of dictionaries.
students = [
    {
        "id": 1,
        "name": "Ada Lovelace",
        "email": "ada.lovelace@uni.ac.uk",
        "course": "Software Development",
        "start_date": "2025-09-22",
        "status": "Enrolled",
        "marks": {"Python": 78, "Databases": 65},
    },
    {
        "id": 2,
        "name": "Alan Turing",
        "email": "alan.turing@uni.ac.uk",
        "course": "Data Science",
        "start_date": "2024-09-23",
        "status": "Enrolled",
        "marks": {"Statistics": 55, "Machine Learning": 48},
    },
    {
        "id": 3,
        "name": "Grace Hopper",
        "email": "grace.hopper@uni.ac.uk",
        "course": "Cyber Security",
        "start_date": "2027-01-25",
        "status": "Applied",
        "marks": {},
    },
    {
        "id": 4,
        "name": "Emily Johnson",
        "email": "emily.johnson@uni.ac.uk",
        "course": "Software Development",
        "start_date": "2025-09-22",
        "status": "Enrolled",
        "marks": {"Python": 85, "Databases": 75},
    },
]


def average(marks: dict[str, int]) -> float | None:
    """Return the average mark, or None if there are no marks yet."""

    if not marks:
        return None

    return round(mean(marks.values()), 1)


def describe_start(start_date: str, today: date) -> str:
    """Return how long ago the course started, or how soon it starts."""

    days = (date.fromisoformat(start_date) - today).days

    # A positive number means the course start date is in the future.
    if days > 0:
        return f"starts in {days} days"

    return f"{-days / 365.25:.1f} years"


def show_students(students: list[dict], today: date) -> None:
    """Print all students in a formatted table."""

    print(
        f"{'ID':<4}{'Name':<20}{'Course':<22}"
        f"{'Status':<10}{'Average':<9}{'Studying for'}"
    )

    for student in students:
        mark = average(student["marks"])
        shown = "-" if mark is None else mark

        print(
            f"{student['id']:<4}{student['name']:<20}"
            f"{student['course']:<22}{student['status']:<10}"
            f"{shown:<9}{describe_start(student['start_date'], today)}"
        )


def count_by_course(students: list[dict]) -> dict:
    """Return the number of students enrolled on each course."""

    course_counts = {}

    for student in students:
        course = student["course"]

        if course not in course_counts:
            course_counts[course] = 0

        course_counts[course] += 1

    return course_counts


def main() -> None:
    """Show today's date, student records and course counts."""

    today = date.today()

    print(
        f"Student Management System, "
        f"{today.strftime('%d %B %Y')}\n"
    )

    show_students(students, today)

    print("\nStudents per course:")

    course_counts = count_by_course(students)

    for course, count in course_counts.items():
        print(f"{course}: {count}")


if __name__ == "__main__":
    main()
