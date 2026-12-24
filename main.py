import csv
import json
import os

FILE_NAME = "students.csv"


def load_students():
    students = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            students = list(reader)

    return students


def save_students(students):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["id", "name", "marks"]
        )

        writer.writeheader()
        writer.writerows(students)


def add_student():
    students = load_students()

    student_id = input("Enter Student ID: ")

    if any(s["id"] == student_id for s in students):
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ")

    try:
        marks = float(input("Enter Marks: "))
    except ValueError:
        print("Invalid marks!")
        return

    student = {
        "id": student_id,
        "name": name,
        "marks": marks
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


def view_students():
    students = load_students()

    if not students:
        print("No student records found.")
        return

    for student in students:
        print(
            student["id"],
            student["name"],
            student["marks"]
        )


def update_student():
    students = load_students()

    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:

            student["name"] = input("Enter New Name: ")

            try:
                student["marks"] = float(
                    input("Enter New Marks: ")
                )
            except ValueError:
                print("Invalid marks!")
                return

            save_students(students)

            print("Student updated successfully!")
            return

    print("Student not found!")


def delete_student():
    students = load_students()

    student_id = input("Enter Student ID to delete: ")

    updated_students = [
        student for student in students
        if student["id"] != student_id
    ]

    if len(updated_students) == len(students):
        print("Student not found!")
        return

    save_students(updated_students)

    print("Student deleted successfully!")


def export_json():
    students = load_students()

    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

    print("Data exported to JSON successfully!")


def main():

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Export to JSON")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            update_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            export_json()

        elif choice == "6":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()