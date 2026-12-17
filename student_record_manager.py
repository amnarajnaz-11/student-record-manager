
import csv


# ==========================================
# 1. LOAD STUDENT RECORDS
# ==========================================

def load_students():

    students = []

    try:
        with open("student_record.csv", "r", encoding="utf-8-sig") as file:

            reader = csv.DictReader(file)

            for student in reader:

                student["Percentage"] = float(student["Percentage"])
                student["Total_Marks"] = int(student["Total_Marks"])
                student["Attendance_Percentage"] = float(student["Attendance_Percentage"])

                student["Maths_Marks"] = int(student["Maths_Marks"])
                student["Physics_Marks"] = int(student["Physics_Marks"])
                student["Programming_Marks"] = int(student["Programming_Marks"])

                students.append(student)

    except FileNotFoundError:
        print("Error: student_record.csv file not found!")

    except (ValueError, KeyError) as error:
        print("Error reading student data:", error)

    return students


# ==========================================
# 2. DISPLAY ALL STUDENTS
# ==========================================

def display_students(students):

    if not students:
        print("No student records available.")
        return

    print("\n========== ALL STUDENT RECORDS ==========")

    for student in students:

        print("\nID:", student["Student_ID"])
        print("Name:", student["Name"])
        print("Branch:", student["Branch"])
        print("Semester:", student["Semester"])
        print("Attendance:", student["Attendance_Percentage"], "%")
        print("Maths:", student["Maths_Marks"])
        print("Physics:", student["Physics_Marks"])
        print("Programming:", student["Programming_Marks"])
        print("Total Marks:", student["Total_Marks"])
        print("Percentage:", student["Percentage"], "%")

        print("----------------------------------------")


# ==========================================
# 3. CLASS STATISTICS
# ==========================================

def class_statistics(students):

    if not students:
        print("No student records available.")
        return

    percentages = [student["Percentage"] for student in students]

    attendance = [student["Attendance_Percentage"] for student in students]

    average = sum(percentages) / len(percentages)

    highest = max(percentages)
    lowest = min(percentages)

    average_attendance = sum(attendance) / len(attendance)

    print("\n========== CLASS STATISTICS ==========")

    print("Total Students:", len(students))
    print("Class Average:", round(average, 2), "%")
    print("Highest Percentage:", highest, "%")
    print("Lowest Percentage:", lowest, "%")
    print("Average Attendance:", round(average_attendance, 2), "%")


# ==========================================
# 4. SHOW TOPPER
# ==========================================

def show_topper(students):

    if not students:
        print("No student records available.")
        return

    topper = max(students, key=lambda student: student["Percentage"])

    print("\n========== CLASS TOPPER ==========")

    print("Student ID:", topper["Student_ID"])
    print("Name:", topper["Name"])
    print("Branch:", topper["Branch"])
    print("Percentage:", topper["Percentage"], "%")
    print("Total Marks:", topper["Total_Marks"])


# ==========================================
# 5. SHOW STUDENT RANKING
# ==========================================

def show_ranking(students):

    if not students:
        print("No student records available.")
        return

    ranking = sorted(
        students,
        key=lambda student: student["Percentage"],
        reverse=True
    )

    print("\n========== STUDENT RANKING ==========")

    print(f"{'Rank':<8}{'Student ID':<15}{'Name':<22}{'Percentage':<12}")

    print("-" * 57)

    for rank, student in enumerate(ranking, start=1):

        print(
            f"{rank:<8}"
            f"{student['Student_ID']:<15}"
            f"{student['Name']:<22}"
            f"{student['Percentage']:.2f}%"
        )


# ==========================================
# 6. SEARCH STUDENT
# ==========================================

def search_student(students):

    if not students:
        print("No student records available.")
        return

    search = input("\nEnter Student ID or Name: ").strip().lower()

    found = False

    for student in students:

        if (
            search == student["Student_ID"].strip().lower()
            or search in student["Name"].strip().lower()
        ):

            print("\n========== STUDENT FOUND ==========")

            print("Student ID:", student["Student_ID"])
            print("Name:", student["Name"])
            print("Branch:", student["Branch"])
            print("Semester:", student["Semester"])
            print("Attendance:", student["Attendance_Percentage"], "%")
            print("Maths:", student["Maths_Marks"])
            print("Physics:", student["Physics_Marks"])
            print("Programming:", student["Programming_Marks"])
            print("Total Marks:", student["Total_Marks"])
            print("Percentage:", student["Percentage"], "%")

            found = True

    if not found:
        print("Student not found!")


# ==========================================
# 7. MAIN MENU
# ==========================================

def main():

    students = load_students()

    if not students:
        print("Unable to load student records. Exiting program.")
        return

    while True:

        print("\n====================================")
        print("     STUDENT RECORD MANAGEMENT")
        print("====================================")

        print("1. Display all students")
        print("2. Class statistics")
        print("3. Show topper")
        print("4. Show ranking")
        print("5. Search student")
        print("6. Exit")

        print("====================================")

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if choice == 1:
            display_students(students)

        elif choice == 2:
            class_statistics(students)

        elif choice == 3:
            show_topper(students)

        elif choice == 4:
            show_ranking(students)

        elif choice == 5:
            search_student(students)

        elif choice == 6:
            print("\nThank you for using Student Record Management System!")
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please select between 1 and 6.")


# ==========================================
# 8. PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":
    main()
