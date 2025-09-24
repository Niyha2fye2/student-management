import json

# File to store student data
FILE = "students.json"

# Load existing data
try:
    with open(FILE, "r") as f:
        students = json.load(f)
except FileNotFoundError:
    students = {}

# Function to save data
def save_data():
    with open(FILE, "w") as f:
        json.dump(students, f, indent=4)

# Function to add student
def add_student():
    student_id = input("Enter Student ID: ")
    if student_id in students:
        print("Student already exists!")
        return
    name = input("Enter Student Name: ")
    marks = {}
    subjects = ["Math", "Science", "English"]
    for sub in subjects:
        marks[sub] = float(input(f"Enter marks for {sub}: "))
    students[student_id] = {"name": name, "marks": marks}
    save_data()
    print("Student added successfully!")

# Function to update student marks
def update_student():
    student_id = input("Enter Student ID to update: ")
    if student_id not in students:
        print("Student not found!")
        return
    for sub, mark in students[student_id]["marks"].items():
        new_mark = float(input(f"Enter new marks for {sub} (current: {mark}): "))
        students[student_id]["marks"][sub] = new_mark
    save_data()
    print("Student marks updated!")

# Function to delete student
def delete_student():
    student_id = input("Enter Student ID to delete: ")
    if student_id in students:
        del students[student_id]
        save_data()
        print("Student deleted successfully!")
    else:
        print("Student not found!")

# Function to view student
def view_student():
    student_id = input("Enter Student ID to view: ")
    if student_id in students:
        student = students[student_id]
        print(f"Name: {student['name']}")
        for sub, mark in student["marks"].items():
            print(f"{sub}: {mark}")
        avg = sum(student["marks"].values()) / len(student["marks"])
        print(f"Average: {avg:.2f}")
        print(f"Grade: {calculate_grade(avg)}")
    else:
        print("Student not found!")

# Function to calculate grade
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

# Function to view all students
def view_all_students():
    if not students:
        print("No students found!")
        return
    for sid, data in students.items():
        print(f"\nID: {sid}")
        print(f"Name: {data['name']}")
        for sub, mark in data["marks"].items():
            print(f"{sub}: {mark}")
        avg = sum(data["marks"].values()) / len(data["marks"])
        print(f"Average: {avg:.2f}, Grade: {calculate_grade(avg)}")

# Main menu
def main():
    while True:
        print("\n--- Student Result Management System ---")
        print("1. Add Student")
        print("2. Update Student Marks")
        print("3. Delete Student")
        print("4. View Student")
        print("5. View All Students")
        print("6. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            update_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            view_student()
        elif choice == "5":
            view_all_students()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()