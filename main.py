# Student Management System
# A simple command-line program to add, view, search, update and
# delete student records. Data is saved in students.json so it
# stays after the program closes.
#
# Author: Abu Sufian - CSE Student | Open Learner

import json
import math
import os

DATA_FILE = "students.json"


def load_students():
    # Load students from the JSON file. If the file does not exist
    # yet (first run), return an empty list.
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            students = json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Saved student data could not be read. Starting with an empty list.")
        return []
    if not isinstance(students, list):
        return []
    clean_students = []
    seen_ids = set()
    for student in students:
        if not isinstance(student, dict):
            continue
        student_id = student.get("id")
        name = student.get("name")
        department = student.get("department")
        cgpa = student.get("cgpa")
        if not isinstance(student_id, str) or not student_id.strip():
            continue
        if not isinstance(name, str) or not name.strip():
            continue
        if not isinstance(department, str) or not department.strip():
            continue
        if isinstance(cgpa, bool) or not isinstance(cgpa, (int, float)):
            continue
        if not valid_cgpa(cgpa):
            continue
        clean_id = student_id.strip()
        if clean_id in seen_ids:
            continue
        seen_ids.add(clean_id)
        clean_students.append({
            "id": clean_id,
            "name": name.strip(),
            "department": department.strip(),
            "cgpa": float(cgpa),
        })
    return clean_students


def valid_cgpa(cgpa):
    return math.isfinite(cgpa) and 0.0 <= cgpa <= 4.0


def save_students(students):
    # Save the full student list to the JSON file.
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)


def find_student(students, student_id):
    # Return the student with the given ID, or None if not found.
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def add_student(students):
    print("\n--- Add Student ---")
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return

    if find_student(students, student_id) is not None:
        print("A student with this ID already exists.")
        return

    name = input("Enter student name: ").strip()
    department = input("Enter department: ").strip()
    if not name or not department:
        print("Name and department cannot be empty.")
        return

    try:
        cgpa = float(input("Enter CGPA (0.0 - 4.0): "))
    except ValueError:
        print("Invalid CGPA. Please enter a number.")
        return

    # CGPA must be between 0.0 and 4.0
    if not valid_cgpa(cgpa):
        print("Invalid CGPA. It must be between 0.0 and 4.0.")
        return

    student = {
        "id": student_id,
        "name": name,
        "department": department,
        "cgpa": cgpa,
    }
    students.append(student)
    save_students(students)
    print("Student added successfully.")


def view_students(students):
    print("\n--- All Students ---")
    if not students:
        print("No students found.")
        return

    print(f"{'ID':<12}{'Name':<25}{'Department':<20}{'CGPA':<6}")
    print("-" * 63)
    for student in students:
        print(
            f"{student['id']:<12}"
            f"{student['name']:<25}"
            f"{student['department']:<20}"
            f"{student['cgpa']:<6}"
        )


def search_student(students):
    print("\n--- Search Student ---")
    student_id = input("Enter student ID to search: ").strip()
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    print(f"ID: {student['id']}")
    print(f"Name: {student['name']}")
    print(f"Department: {student['department']}")
    print(f"CGPA: {student['cgpa']}")


def update_student(students):
    print("\n--- Update Student ---")
    student_id = input("Enter student ID to update: ").strip()
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    print("Leave a field blank to keep the current value.")

    new_department = input(
        f"New department (current: {student['department']}): "
    ).strip()

    new_cgpa = input(f"New CGPA (current: {student['cgpa']}): ").strip()
    cgpa = student["cgpa"]
    if new_cgpa:
        try:
            cgpa = float(new_cgpa)
        except ValueError:
            print("Invalid CGPA. Update cancelled.")
            return
        if not valid_cgpa(cgpa):
            print("Invalid CGPA. It must be between 0.0 and 4.0.")
            return

    if new_department:
        student["department"] = new_department
    student["cgpa"] = cgpa

    save_students(students)
    print("Student updated successfully.")


def delete_student(students):
    print("\n--- Delete Student ---")
    student_id = input("Enter student ID to delete: ").strip()
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    confirm = input(
        f"Are you sure you want to delete {student['name']}? (y/n): "
    ).strip().lower()
    if confirm == "y":
        students.remove(student)
        save_students(students)
        print("Student deleted successfully.")
    else:
        print("Delete cancelled.")


def main():
    students = load_students()

    while True:
        print("\n=== Student Management System ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
