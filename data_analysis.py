# ==================================================
# CLUSTER 1: IMPORT LIBRARIES AND LOAD STUDENT DATA
# ==================================================

import numpy as np
from student_record_manager import load_students

students= load_students()
print(len(students))
print(students[0])

# ==================================================
# CLUSTER 2: EXTRACT DATA
# ==================================================

# Extract Maths marks
marks_maths = np.array([
    student["Maths_Marks"] for student in students
])
print("Maths_Marks:",marks_maths)

# Extract Physics marks
marks_physics = np.array([
    student["Physics_Marks"] for student in students
])
print("Physics_Marks:",marks_physics)

# Extract Programming marks
marks_programming = np.array([
    student["Programming_Marks"] for student in students
])
print("Programming_Marks:",marks_programming)

# Extract student names
names = np.array([
    student["Name"] for student in students
])

# Extract student percentages
percentages = np.array([
    student["Percentage"] for student in students
])
percentages = np.round(percentages, 2)

# Extract attendance percentages
attendances = np.array([
    student["Attendance_Percentage"] for student in students
])

# ==================================================
# CLUSTER 3: SUBJECT-WISE STATISTICAL ANALYSIS
# ==================================================

def subject_analysis():
        #Task 1: Calculate average Maths marks.
    average_maths=round(np.mean(marks_maths),2)
    print("average marks of maths=", average_maths)

        #Task 2: Calculate average Physics marks.
    average_physics=round(np.mean(marks_physics),2)
    print("average marks of physics=", average_physics)

        #Task 3: Calculate average Programming marks.
    average_programming=round(np.mean(marks_programming),2)
    print("average marks of programming=", average_programming)

    #Task 4: Find the highest and lowest marks in each subject.
    highest_maths=np.max(marks_maths)
    highest_phy=np.max(marks_physics)
    highest_programming=np.max(marks_programming)

    lowest_maths=np.min(marks_maths)
    lowest_phy=np.min(marks_physics)
    lowest_programming=np.min(marks_programming)

    print("highest maths mark:",highest_maths)
    print("highest physics mark:",highest_phy)
    print("highest programming mark:",highest_programming)

    print("lowest maths mark:",lowest_maths)
    print("lowest physics mark:",lowest_phy)
    print("lowest programming mark:",lowest_programming)

# ==================================================
# CLUSTER 4: STUDENT PERFORMANCE ANALYSIS
# ==================================================

def performance_analysis():
    
    # Task 5: Find students who scored above 80%.
    print("students who scored above 80%:",names[percentages>80])


    # Task 6: Find students who scored below 50%.
    print("students who scored below 50%:",names[percentages<50])


    # Task 7: Calculate the overall class average percentage.
    average_percentage=round(np.mean(percentages),2)
    print("overall class average percentage:",average_percentage)


    # Task 8: Find students who scored above the class average.
    print("students who scored above the class average:",names[percentages>average_percentage])


    # Task 9: Find the topper of the class.
    topper=np.argmax(percentages)
    print(f"topper:{names[topper]} | {percentages[topper]}%")

    # Task 10: Display the top 5 students.
    sorted_indexes=np.argsort(percentages)
    top_5=sorted_indexes[-5:][::-1]
    print("the top 5 students:")
    for index in top_5:
        print(f"{names[index]} | {percentages[index]:.2f}")


# ==================================================
# CLUSTER 5: ATTENDANCE ANALYSIS
# ==================================================

def attendance_analysis():

    # Task 11: Calculate the average attendance percentage.
    average_attendance=round(np.mean(attendances),2)
    print("average attendance percentage:",average_attendance)


    # Task 12: Find students with attendance below 75%.
    print(f"students with attendance below 75%: {names[attendances<75]}")


    # Task 13: Find students with attendance above 90%.
    print(f"students with attendance above 90%: {names[attendances>90]}")

# ==================================================
# CLUSTER 6: COMBINED ATTENDANCE AND PERFORMANCE ANALYSIS
# ==================================================

def combined_analysis():


    # Task 14: Find students who have both attendance below 75% AND marks percentage below 50%. 
    condition=(attendances<75) & (percentages<50)
    for index in np.where(condition)[0]:
        print(f"{names[index]}: attendance:{attendances[index]}| percentage:{percentages[index]}")

    # Task 15: Calculate the correlation between attendance and marks percentage. 
    correlation=np.corrcoef(attendances,percentages)[0,1]
    print("correlation between attendance and marks percentage:",round(correlation,4))

    # Task 16: Find the student with the highest attendance percentage
    highest_index=np.argmax(attendances)
    print(f"student with the highest attendance percentage:{names[highest_index]} | {attendances[highest_index]}")

    # Task 17: Find the student with the lowest attendance percentage.
    lowest_index=np.argmin(attendances)
    print(f"student with the lowest attendance percentage:{names[lowest_index]} | {attendances[lowest_index]}")


    # Task 18: Calculate average marks percentage
    # for students whose attendance is above 75%.
    condition=attendances>75
    filtered_percentage=percentages[condition]
    avg_marks_percentage=round(np.mean(filtered_percentage),2)
    print("average marks percentage for students whose attendance is above 75%=",avg_marks_percentage)


    # Task 19: Find students with attendance above 90%
    # but marks percentage below 50%.
    condition=(attendances>90) & (percentages<50)
    print(f"students with attendance above 90% but marks percentage below 50%:")
    for index in np.where(condition)[0]:
        print(f"{names[index]}|attendance:{attendances[index]} | marks:{percentages[index]}")

    # Task 20: Calculate average marks percentage
    # for students whose attendance is below 75%.
    condition= attendances<75
    filtered_students=percentages[condition]
    avg=round(np.mean(filtered_students),2)
    print(f"average marks percentage for students whose attendance is below 75%:{avg}")

# ==================================================
# CLUSTER 7: MAIN MENU
# ==================================================

def main_menu():

    while True:

        print("\n================================")
        print("       STUDENT DATA ANALYSIS")
        print("================================")
        print("1. Subject-wise Analysis")
        print("2. Student Performance Analysis")
        print("3. Attendance Analysis")
        print("4. Combined Analysis")
        print("5. Exit")
        print("================================")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            subject_analysis()

        elif choice == "2":
            performance_analysis()

        elif choice == "3":
            attendance_analysis()

        elif choice == "4":
            combined_analysis()

        elif choice == "5":
            print("\nThank you for using Student Data Analysis!")
            break

        else:
            print("\nInvalid choice! Please enter a number between 1 and 5.")


# ==================================================
# PROGRAM EXECUTION
# ==================================================

if __name__ == "__main__":
    main_menu()
