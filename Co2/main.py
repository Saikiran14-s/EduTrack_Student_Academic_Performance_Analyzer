# EduTrack - Student Academic Performance Analyzer
# CO2 - Improved Version

import json
import csv
from pathlib import Path
from dataclasses import dataclass, asdict
from collections import Counter, defaultdict


FILE = Path("students.json")
CSV_FILE = Path("students.csv")


# =====================================
# MEMBER 1: DATA MODEL AND FOUNDATIONS
# =====================================

@dataclass
class Student:
    roll_no: str
    name: str
    subjects: dict[str, float]
    attendance: float

    def average(self):
        if not self.subjects:
            return 0.0
        return sum(self.subjects.values()) / len(self.subjects)


students = []


# =====================================
# MEMBER 2: VALIDATION AND FILE HANDLING
# =====================================

def validate_marks(marks):
    return 0 <= marks <= 100


def find_student(roll_no):
    for student in students:
        if student.roll_no == roll_no:
            return student
    return None


def add_student():
    roll = input("Enter Roll Number: ").strip()

    if not roll or find_student(roll):
        print("Invalid or duplicate roll number!")
        return

    name = input("Enter Student Name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    subjects = {}

    try:
        count = int(input("Number of subjects: "))

        if count <= 0:
            print("Enter at least one subject!")
            return

        for i in range(count):
            subject = input("Subject Name: ").strip()

            if not subject or subject in subjects:
                print("Invalid or duplicate subject!")
                return

            marks = float(input("Marks (0-100): "))

            if not validate_marks(marks):
                print("Invalid marks!")
                return

            subjects[subject] = marks

        attendance = float(input("Attendance (0-100): "))

        if not validate_marks(attendance):
            print("Invalid attendance!")
            return

        student = Student(
            roll, name, subjects, attendance
        )

        students.append(student)
        save_json()

        print("Student added successfully!")

    except ValueError:
        print("Please enter valid numeric values!")


def view_students():
    if not students:
        print("No records available!")
        return

    for s in students:
        print("\nRoll Number:", s.roll_no)
        print("Name:", s.name)
        print("Subjects:", s.subjects)
        print("Attendance:", s.attendance)
        print("Average:", round(s.average(), 2))


def search_student():
    roll = input("Enter Roll Number: ").strip()
    student = find_student(roll)

    if student:
        print(asdict(student))
    else:
        print("Student not found!")


def update_student():
    roll = input("Enter Roll Number: ").strip()
    student = find_student(roll)

    if student is None:
        print("Student not found!")
        return

    print("1. Update Name")
    print("2. Update Attendance")
    print("3. Update Subject Marks")

    choice = input("Enter choice: ")

    try:
        if choice == "1":
            name = input("Enter New Name: ").strip()
            if name:
                student.name = name

        elif choice == "2":
            attendance = float(input("New Attendance: "))
            if not validate_marks(attendance):
                print("Invalid attendance!")
                return
            student.attendance = attendance

        elif choice == "3":
            subject = input("Enter Subject: ").strip()

            if subject not in student.subjects:
                print("Subject not found!")
                return

            marks = float(input("Enter New Marks: "))

            if not validate_marks(marks):
                print("Invalid marks!")
                return

            student.subjects[subject] = marks

        else:
            print("Invalid choice!")
            return

        save_json()
        print("Record updated successfully!")

    except ValueError:
        print("Enter a valid number!")


# =====================================
# MEMBER 3: DATA ANALYSIS AND CALCULATIONS
# =====================================

def student_ranking():
    if not students:
        print("No records available!")
        return

    ranked = sorted(
        students,
        key=lambda s: s.average(),
        reverse=True
    )

    print("\nSTUDENT RANKING")

    for rank, s in enumerate(ranked, 1):
        print(
            rank, s.name,
            "Average:", round(s.average(), 2)
        )


def pass_percentage():
    if not students:
        print("No records available!")
        return

    passed = sum(
        1 for s in students
        if s.subjects and all(
            mark >= 40 for mark in s.subjects.values()
        )
    )

    percentage = (passed / len(students)) * 100

    print("Pass Percentage:", round(percentage, 2), "%")


def attendance_analysis():
    if not students:
        print("No records available!")
        return

    average = sum(s.attendance for s in students) / len(students)

    print("Average Attendance:", round(average, 2), "%")

    for s in students:
        status = "Good" if s.attendance >= 75 else "Low"
        print(s.name, "-", status)


def subject_analysis():
    subject_marks = defaultdict(list)

    for s in students:
        for subject, marks in s.subjects.items():
            subject_marks[subject].append(marks)

    if not subject_marks:
        print("No subject records available!")
        return

    print("\nSUBJECT-WISE AVERAGES")

    for subject, marks in subject_marks.items():
        average = sum(marks) / len(marks)
        print(subject, ":", round(average, 2))


# =====================================
# MEMBER 4: CHARTS AND INTERPRETATION
# =====================================

def performance_distribution():
    if not students:
        print("No records available!")
        return

    grades = Counter()

    for s in students:
        avg = s.average()

        if avg >= 75:
            grades["Excellent"] += 1
        elif avg >= 60:
            grades["Good"] += 1
        elif avg >= 40:
            grades["Pass"] += 1
        else:
            grades["Fail"] += 1

    print("\nPERFORMANCE DISTRIBUTION")

    for grade, count in grades.items():
        print(grade, ":", count, "*" * count)


def summary_report():
    if not students:
        print("No records available!")
        return

    print("\n===== EDUTRACK SUMMARY =====")
    print("Total Students:", len(students))

    print("Top Student:")

    top = max(students, key=lambda s: s.average())

    print(top.name, "-", round(top.average(), 2))

    pass_percentage()
    attendance_analysis()
    subject_analysis()
    performance_distribution()


# =====================================
# MEMBER 5: JSON AND CSV INTEGRATION
# =====================================

def save_json():
    try:
        data = [asdict(s) for s in students]

        with FILE.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

        print("JSON file saved!")

    except (OSError, TypeError) as e:
        print("Save error:", e)


def load_json():
    if not FILE.exists():
        print("No saved JSON file found.")
        return

    try:
        with FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, list):
            raise ValueError("Invalid JSON format!")

        loaded = []

        for item in data:
            student = Student(
                roll_no=str(item["roll_no"]),
                name=str(item["name"]),
                subjects={
                    str(k): float(v)
                    for k, v in item["subjects"].items()
                },
                attendance=float(item["attendance"])
            )

            if (not student.roll_no or not student.name
                    or not student.subjects
                    or not all(validate_marks(m)
                               for m in student.subjects.values())
                    or not validate_marks(student.attendance)):
                raise ValueError("Invalid student record!")

            loaded.append(student)

        rolls = [s.roll_no for s in loaded]

        if len(rolls) != len(set(rolls)):
            raise ValueError("Duplicate roll numbers in file!")

        students.clear()
        students.extend(loaded)

        print("JSON records loaded successfully!")

    except (OSError, ValueError, KeyError, TypeError) as e:
        print("File loading error:", e)


def export_csv():
    try:
        with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=[
                    "roll_no", "name", "subjects", "attendance"
                ]
            )

            writer.writeheader()

            for s in students:
                writer.writerow({
                    "roll_no": s.roll_no,
                    "name": s.name,
                    "subjects": json.dumps(s.subjects),
                    "attendance": s.attendance
                })

        print("CSV exported successfully!")

    except OSError as e:
        print("CSV export error:", e)


def import_csv():
    if not CSV_FILE.exists():
        print("CSV file not found!")
        return

    added = 0
    skipped = 0

    try:
        with CSV_FILE.open("r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            required = {
                "roll_no", "name", "subjects", "attendance"
            }

            if not reader.fieldnames or not required.issubset(
                set(reader.fieldnames)
            ):
                raise ValueError("Invalid CSV columns!")

            for row in reader:
                try:
                    roll = row["roll_no"].strip()

                    if not roll or find_student(roll):
                        skipped += 1
                        continue

                    subjects = json.loads(row["subjects"])

                    if not isinstance(subjects, dict) or not subjects:
                        raise ValueError("Invalid subjects")

                    subjects = {
                        str(k): float(v)
                        for k, v in subjects.items()
                    }

                    attendance = float(row["attendance"])

                    if (not row["name"].strip()
                            or not all(validate_marks(v)
                                       for v in subjects.values())
                            or not validate_marks(attendance)):
                        raise ValueError("Invalid values")

                    students.append(
                        Student(
                            roll,
                            row["name"].strip(),
                            subjects,
                            attendance
                        )
                    )

                    added += 1

                except (ValueError, TypeError, KeyError):
                    skipped += 1

        save_json()

        print("Imported:", added)
        print("Skipped:", skipped)

    except (OSError, ValueError) as e:
        print("CSV import error:", e)


# =====================================
# MAIN PROGRAM
# =====================================

def main():
    load_json()

    while True:
        print("\n===== EDUTRACK SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Student Ranking")
        print("6. Pass Percentage")
        print("7. Attendance Analysis")
        print("8. Subject Analysis")
        print("9. Performance Distribution")
        print("10. Summary Report")
        print("11. Save JSON")
        print("12. Export CSV")
        print("13. Import CSV")
        print("14. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            student_ranking()
        elif choice == "6":
            pass_percentage()
        elif choice == "7":
            attendance_analysis()
        elif choice == "8":
            subject_analysis()
        elif choice == "9":
            performance_distribution()
        elif choice == "10":
            summary_report()
        elif choice == "11":
            save_json()
        elif choice == "12":
            export_csv()
        elif choice == "13":
            import_csv()
        elif choice == "14":
            print("Thank you for using EduTrack!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()