# EduTrack - Student Academic Performance Analyzer
# CO1 - Basic Version

students = []


# MEMBER 1: Data Model
def create_student(roll_no, name, subjects, attendance):
    return {
        "roll_no": roll_no,
        "name": name,
        "subjects": subjects,
        "attendance": attendance
    }


# MEMBER 2: Input and Validation
def add_student():
    roll_no = input("Enter Roll Number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll number already exists!")
            return

    name = input("Enter Student Name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    subjects = {}
    count = int(input("Enter number of subjects: "))

    if count <= 0:
        print("Enter at least one subject!")
        return

    for i in range(count):
        subject = input("Enter Subject Name: ").strip()

        if not subject or subject in subjects:
            print("Invalid or duplicate subject!")
            return

        marks = float(input("Enter Marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Invalid marks!")
            return

        subjects[subject] = marks

    attendance = float(input("Enter Attendance (0-100): "))

    if attendance < 0 or attendance > 100:
        print("Invalid attendance!")
        return

    student = create_student(
        roll_no, name, subjects, attendance
    )

    students.append(student)
    print("Student added successfully!")


# MEMBER 2: Display Students
def view_students():
    if not students:
        print("No student records found!")
        return

    for student in students:
        print("\nRoll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Subjects:", student["subjects"])
        print("Attendance:", student["attendance"])


# MEMBER 2: Search Student
def search_student():
    roll_no = input("Enter Roll Number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print(student)
            return

    print("Student not found!")


# MEMBER 3: Data Analysis
def calculate_average(student):
    marks = student["subjects"].values()
    return sum(marks) / len(marks)


def calculate_pass_percentage():
    total = len(students)

    if total == 0:
        print("No records available!")
        return

    passed = sum(
        1 for s in students
        if calculate_average(s) >= 40
    )

    percentage = (passed / total) * 100
    print("Pass Percentage:", percentage, "%")


def student_ranking():
    if not students:
        print("No records available!")
        return

    ranked = sorted(
        students,
        key=calculate_average,
        reverse=True
    )

    print("\nSTUDENT RANKING")

    for rank, student in enumerate(ranked, 1):
        print(
            rank, student["name"],
            "Average:", round(calculate_average(student), 2)
        )


# MEMBER 4: Charts and Interpretation
def performance_report():
    if not students:
        print("No records available!")
        return

    print("\nPERFORMANCE REPORT")

    for student in students:
        average = calculate_average(student)

        if average >= 75:
            grade = "Excellent"
        elif average >= 60:
            grade = "Good"
        elif average >= 40:
            grade = "Pass"
        else:
            grade = "Fail"

        print(student["name"], "-", grade)

    print("\nATTENDANCE REPORT")

    for student in students:
        print(
            student["name"],
            "-", student["attendance"], "%"
        )


# MEMBER 5: Main Program and Integration
def main():
    while True:
        print("\n===== EDUTRACK SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Calculate Pass Percentage")
        print("5. Student Ranking")
        print("6. Performance Report")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            calculate_pass_percentage()
        elif choice == "5":
            student_ranking()
        elif choice == "6":
            performance_report()
        elif choice == "7":
            print("Thank you for using EduTrack!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()