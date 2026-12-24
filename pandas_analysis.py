
import pandas as pd
import numpy as np





# ============================================================
# MODULE 1: DATA LOADING AND DATASET UNDERSTANDING
# ============================================================

# Task 1.1 - Load the CSV dataset
def load_data():

    students=pd.read_csv("student_record.csv", encoding="utf-8-sig")
    print("Dataset loaded successfully!")

    return students

def understand_data(students):

    # Task 1.2 - Display the first 5 student records
    print("\ndetails of first 5 stufents:")
    print(students.head(5))

    # Task 1.3 - Display the last 5 student records
    print("\ndetails of last 5 stufents:")
    print(students.tail(5))

    # Task 1.4 - Display the number of rows and columns
    print("\nnumber of rows and columns:",students.shape)

    # Task 1.5 - Display all column names
    print("\nDisplay all column names:",students.columns)

    # Task 1.6 - Display dataset information and data types
    print("\ndataset information and data types:")
    students.info()

    # Task 1.7 - Generate statistical summary of numerical columns
    print("\n Statistical summary:")
    print(students.describe())

    # Task 1.8 - Display the number of unique values in each column
    print("\nnumber of unique values in each column:")
    print(students.nunique())



# ============================================================
# MODULE 2: DATA CLEANING AND DATA QUALITY
# ============================================================

def clean_data(students):

    # Task 2.1 - Check for missing values in the dataset
    print("\nCheck for missing values in the dataset:")
    print(students.isna().sum())

    # Task 2.2 - Count missing values in each column
    print("\nCount of missing values in each column:")
    print(students.isna().sum())

    # Task 2.3 - Check the total number of duplicate records
    print("\ntotal number of duplicate records:",students.duplicated().sum())

    # Task 2.4 - Display duplicate records
    print("\nDisplay duplicate records:")
    duplicate_records=students[
        students.duplicated()]
    if duplicate_records.empty:
        print("no duplicate records found!")
    else:
        print(duplicate_records)

    # Task 2.5 - Remove duplicate records if present
    print("\nRemove duplicate records if present:")
    if students.duplicated().sum()>0:
        students=students.drop_duplicates()
        print("Duplicate records found and removed.")
    else:
        print("No duplicate records found. Dataset is unchanged.")


    # Task 2.6 - Check data types of all columns
    print("\ndata types of all columns:")
    print(students.dtypes)

    # Task 2.7 - Check whether Student_ID contains duplicates
    print("Duplicate Student_ID's: ",students["Student_ID"].duplicated().sum())

    # Task 2.8 - Check for invalid attendance values
    # Attendance should be between 0 and 100
    invalid_attendance=students[
        (~students["Attendance_Percentage"].between(0,100))
    ]
    print("\nCheck for invalid attendance:",len(invalid_attendance))

    # Task 2.9 - Check for invalid subject marks
    # Marks should be within the valid scoring range
    subjects=["Maths_Marks","Physics_Marks", "Programming_Marks"]
    invalid_marks=students[
        ~students[subjects].apply(
            lambda x: x.between(0,100)
        ).all(axis=1)
    ]
    print("\nCheck for invalid subject marks:",len(invalid_marks))

    # Task 2.10 - Check for invalid percentage values
    invalid_percentage=students[
        (students["Percentage"]<0)|(students["Percentage"]>100)
    ]
    print("\nCheck for invalid percentage values:",len(invalid_percentage))

    # Task 2.11 - Check for missing or empty student names
    print("\nCheck for missing or empty student names")
    invalid_name=students[
        (students["Name"].isna()) | (students["Name"].str.strip() == "")
    ]
    if invalid_name.empty:
        print("\tNo invalid student names found!")
    else:
        print("\tInvalid student names found:")
        print(invalid_name)
        print("\tTotal invalid names:", len(invalid_name))


    # Task 2.12 - Clean unnecessary spaces in text columns
    text_columns = ["Student_ID", "Name", "Branch"]

    students[text_columns] = students[text_columns].apply(
        lambda x: x.str.strip()
    )
    print("\nUnnecessary spaces removed from text columns for invalid datas.")

    return students



#============================================================
#MODULE 3: BASIC STATISTICAL ANALYSIS
#============================================================

def statistical_analysis(students):

    # Task 3.1 - Calculate average Maths marks
    average_maths=students["Maths_Marks"].mean()
    print("\naverage Maths marks:",round(average_maths,2))

    # Task 3.2 - Calculate average Physics marks
    average_physics=students["Physics_Marks"].mean()
    print("\naverage Physics marks:",round(average_physics,2))

    # Task 3.3 - Calculate average Programming marks
    average_programming=students["Programming_Marks"].mean()
    print("\naverage programming marks:",round(average_programming,2))

    # Task 3.4 - Find the highest marks in each subject
    subjects=["Maths_Marks","Physics_Marks","Programming_Marks"]
    highest_marks=students[subjects].max()
    print("\nhighest marks in each subject:")
    print(highest_marks)

    # Task 3.5 - Find the lowest marks in each subject
    lowest_marks=students[subjects].min()
    print("\nlowest marks in each subject:")
    print(lowest_marks)

    # Task 3.6 - Calculate average Total_Marks
    average_total=students["Total_Marks"].mean()
    print("\naverage Total_Marks:",round(average_total,2))

    # Task 3.7 - Calculate average Percentage
    average_percentage=students["Percentage"].mean()
    print("\naverage Percentage:",round(average_percentage,2))

    # Task 3.8 - Calculate median Percentage
    median_percentage=students["Percentage"].median()
    print("\nmedian Percentage:",round(median_percentage,2))

    # Task 3.9 - Calculate standard deviation of subject marks
    std_subjects=students[subjects].std()
    print("\nstandard deviation of subject marks:")
    print(std_subjects)

    # Task 3.10 - Calculate the overall average attendance
    average_attendance=students["Attendance_Percentage"].mean()
    print("\noverall average attendance:",round(average_attendance,2))

    # Task 3.11 - Display statistical summary of subject marks
    print("\nstatistical summary of subject marks:")
    print(students[subjects].describe())


# ============================================================
# MODULE 4: STUDENT PERFORMANCE ANALYSIS
# ============================================================

def performance_analysis(students):


    # Task 4.1 - Find the top 5 performing students
    print("\ntop 5 performing students:")
    top = students.sort_values(by="Percentage", ascending=False).head(5)
    print(top[["Student_ID", "Name", "Percentage"]])

    # Task 4.2 - Find the 5 lowest-performing students
    print("\n5 lowest-performing students:")
    low = students.sort_values(by="Percentage", ascending=True).head(5)
    print(low[["Student_ID", "Name", "Percentage"]])

    # Task 4.3 - Find students scoring above 80%
    print("\nstudents scoring above 80%:")
    top_students=students[
        students["Percentage"]>80]
    print(top_students)

    # Task 4.4 - Find students scoring below 50%
    print("\nstudents scoring below 50%:")
    weak_students=students[
        students["Percentage"]<50]
    print(weak_students)


    # Task 4.5 - Find students scoring between 50% and 80%
    print(f"\nstudents scoring between 50% and 80%:")
    average_students=students[
        students["Percentage"].between(50,80)]
    print(average_students)

    # Task 4.6 - Sort students by Percentage in descending order
    print("\nSort students by Percentage in descending order:")
    sorted_students= students.sort_values(by="Percentage", ascending=False)
    print(sorted_students)

    # Task 4.7 - Rank students based on Percentage
    print("\nRank of students based on Percentage:")
    students["rank"]=students["Percentage"].rank(
        ascending=False, method="dense"
    )
    students["rank"]=students["rank"].astype(int)
    print(students[["Student_ID", "Name", "Percentage", "rank"]].sort_values("rank"))

    # Task 4.8 - Find the Maths topper
    maths_topper=students.sort_values(by="Maths_Marks", ascending=False).head(1)
    print("\nMaths topper:",maths_topper[["Student_ID", "Name","Maths_Marks"]])

    # Task 4.9 - Find the Physics topper
    physicss_topper=students.sort_values(by="Physics_Marks", ascending=False).head(1)
    print("\nPhysics topper:",physicss_topper[["Student_ID", "Name","Physics_Marks"]])

    # Task 4.10 - Find the Programming topper
    programming_topper=students.sort_values(by="Programming_Marks", ascending=False).head(1)
    print("\nMaths topper:",programming_topper[["Student_ID", "Name","Programming_Marks"]])

    # Task 4.11 - Find students who scored above 70 marks
    # in all three subjects
    print("\nstudents who scored above 70 marks in all three subjects:")
    subjects=["Maths_Marks","Physics_Marks","Programming_Marks"]
    toppers=students[
        (students[subjects]>70).all(axis=1)
    ]
    print(toppers[["Student_ID", "Name","Maths_Marks","Physics_Marks","Programming_Marks"]])

    # Task 4.12 - Compare the three subject marks of each student

    subjects = ["Maths_Marks", "Physics_Marks", "Programming_Marks"]

    # Find the highest-scoring subject for each student
    students["Highest_Subject"] = students[subjects].idxmax(axis=1)

    # Find the highest mark
    students["Highest_Mark"] = students[subjects].max(axis=1)

    # Find the lowest-scoring subject for each student
    students["Lowest_Subject"] = students[subjects].idxmin(axis=1)

    # Find the lowest mark
    students["Lowest_Mark"] = students[subjects].min(axis=1)

    # Display the comparison
    print("\nComparison of subject marks for each student:")

    print(students[[
        "Student_ID",
        "Name",
        "Maths_Marks",
        "Physics_Marks",
        "Programming_Marks",
        "Highest_Subject",
        "Highest_Mark",
        "Lowest_Subject",
        "Lowest_Mark"
    ]])

    return students


# ============================================================
# MODULE 5: BRANCH-WISE PERFORMANCE ANALYSIS
# ============================================================

def branch_analysis(students):


    # Task 5.1 - Count students in each branch
    print("\nCount of students in each branch:")
    print(students["Branch"].value_counts())

    # Task 5.2 - Calculate average Percentage for each branch
    print("\nAverage Percentage for each branch:")
    print(students.groupby("Branch")["Percentage"].mean())


    # Task 5.3 - Calculate average Maths marks by branch
    print("\nAverage Maths marks by branch:")
    print(students.groupby("Branch")["Maths_Marks"].mean())

    # Task 5.4 - Calculate average Physics marks by branch
    print("\nAverage Physics marks by branch:")
    print(students.groupby("Branch")["Physics_Marks"].mean())


    # Task 5.5 - Calculate average Programming marks by branch
    print("\nAverage Programming marks by branch:")
    print(students.groupby("Branch")["Programming_Marks"].mean())


    # Task 5.6 - Find the highest Percentage in each branch
    print("\nHighest Percentage in each branch:")
    print(students.groupby("Branch")["Percentage"].max())

    # Task 5.7 - Find the lowest Percentage in each branch
    print("\nLowest Percentage in each branch:")
    print(students.groupby("Branch")["Percentage"].min())

    # Task 5.8 - Compare the overall performance of branches
    print("\nOverall performance of branches:")
    branch_comparison=students.groupby("Branch").agg(
        Total_Students=("Student_ID", "count"),
        Average_Percentage=("Percentage", "mean"),
        Average_Maths=("Maths_Marks", "mean"),
        Average_Physics=("Physics_Marks", "mean"),
        Average_Programming=("Programming_Marks", "mean"),
        Average_Attendance=("Attendance_Percentage", "mean")
    ).round(2)
    print(branch_comparison)

    # Task 5.9 - Find the best-performing branch based on average Percentage
    average_branch=students.groupby("Branch")["Percentage"].mean()
    best_branch=average_branch.idxmax()
    average_best_branch=average_branch.max()
    print(f"\nBest-performing branch: {best_branch} : {average_best_branch:.2f}%")

    # Task 5.10 - Analyse performance semester-wise
    semester_performance = students.groupby("Semester")["Percentage"].mean()
    print("\nSemester-wise average performance:")
    print(semester_performance.round(2))

    # Task 5.11 - Compare subject performance across branches

    branch_subject_comparison = students.groupby("Branch")[
        ["Maths_Marks", "Physics_Marks", "Programming_Marks"]
    ].mean().round(2)

    print("\nSubject performance comparison across branches:")
    print(branch_subject_comparison)
    return branch_comparison


# ============================================================
# MODULE 6: ATTENDANCE ANALYSIS
# ============================================================

def attendance_analysis(students):

    # Task 6.1 - Calculate average attendance
    average_attendance = students["Attendance_Percentage"].mean()
    print("\nOverall average attendance:", round(average_attendance, 2), "%")

    # Task 6.2 - Find students with attendance below 75%
    print("\nStudents with attendance below 75%:")
    low_attendance= students[
        students["Attendance_Percentage"]<75
    ]
    print(low_attendance[[
        "Student_ID", "Name", "Attendance_Percentage", "Percentage"
    ]])

    # Task 6.3 - Find students with attendance above 90%
    print("\nStudents with attendance above 90%:")
    high_attendance= students[
        students["Attendance_Percentage"]>90
    ]
    print(high_attendance[[
        "Student_ID", "Name", "Attendance_Percentage", "Percentage"
    ]])


    # Task 6.4 - Find students with attendance between 75% and 90%
    print(f"\nstudents with attendance between 75% and 90%:")
    good_attendance = students[
        students["Attendance_Percentage"].between(75,90)]
    print(good_attendance[[
        "Student_ID", "Name", "Attendance_Percentage", "Percentage"
    ]])  


    # Task 6.5 - Find students with low attendance and low Percentage
    new_students=students[
        (students["Attendance_Percentage"]<75) & (students["Percentage"]<40) 
        ]
    print("Students needing academic support:", len(new_students))
    print(new_students[[
        "Student_ID", "Name", "Attendance_Percentage", "Percentage"
    ]])  

    # Task 6.6 - Find students with high attendance and high Percentage
    new_students=students[
        (students["Attendance_Percentage"]>75) & (students["Percentage"]>70) 
        ]
    print("\nStudents having great academics:", len(new_students))
    print(new_students[[
        "Student_ID", "Name", "Attendance_Percentage", "Percentage"
    ]]) 

    # Task 6.7 - Compare average Percentage of high-attendance
    # and low-attendance groups
    # High-attendance group
    high_attendance = students[
        students["Attendance_Percentage"] >= 90
    ]

    # Low-attendance group
    low_attendance = students[
        students["Attendance_Percentage"] < 75
    ]

    # Calculate average Percentage
    high_avg = high_attendance["Percentage"].mean()
    low_avg = low_attendance["Percentage"].mean()

    # Display comparison
    print("\nAverage Percentage comparison:")
    print(f"High attendance group: {high_avg:.2f}%")
    print(f"Low attendance group: {low_avg:.2f}%")

    # Task 6.8 - Calculate correlation between Attendance_Percentage
    # and Percentage
    correlation=students["Attendance_Percentage"].corr(
        students["Percentage"]
    )
    print("\nCorrelation between attendance and academic percentage:")
    print(round(correlation, 3))

    # Task 6.9 - Compare attendance and academic performance
    # across different branches
    branch_attendance_performance = students.groupby("Branch").agg(
        Average_Attendance=("Attendance_Percentage", "mean"),
        Average_Academic_Percentage=("Percentage", "mean")
    ).round(2)

    print("\nAttendance and academic performance across branches:")
    print(branch_attendance_performance)


    # Task 6.10 - Analyse attendance semester-wise
    semester_attendance = students.groupby("Semester")["Attendance_Percentage"].mean()

    print("\nSemester-wise average attendance:")
    print(semester_attendance.round(2))

    return branch_attendance_performance


# ============================================================
# MODULE 7: FINAL REPORTING AND EXPORTING
# ============================================================

def generate_reports(students):

    # Task 7.1 - Display final cleaned dataset

    print("\nFinal cleaned student dataset:")
    print(students)
    print("\nTotal records:", len(students))

    # Task 7.2 - Display important statistical findings

    print("\nImportant Statistical Findings:")

    print("\nAverage Percentage:", round(students["Percentage"].mean(), 2))
    print("Average Attendance:", round(students["Attendance_Percentage"].mean(), 2))

    print("\nHighest Percentage:", students["Percentage"].max())
    print("Lowest Percentage:", students["Percentage"].min())

    print("\nAverage Subject Marks:")
    print(students[["Maths_Marks", "Physics_Marks", "Programming_Marks"]].mean().round(2))


    # Task 7.3 - Display top-performing students

    top_students = students.sort_values(
        by="Percentage", ascending=False
    ).head(5)

    print("\nTop 5 Performing Students:")
    print(top_students[["Student_ID", "Name", "Branch", "Percentage"]])

    # Task 7.4 - Display students who need academic support

    support_students = students[
        (students["Percentage"] < 50) |
        (students["Attendance_Percentage"] < 75)
    ]

    print("\nStudents Who Need Academic Support:")

    if support_students.empty:
        print("No students require academic support based on these criteria.")
    else:
        print(support_students[[
            "Student_ID",
            "Name",
            "Branch",
            "Attendance_Percentage",
            "Percentage"
        ]])

    print("\nTotal students requiring support:", len(support_students))

    # Task 7.5 - Display branch-wise performance summary

    branch_summary = students.groupby("Branch").agg(
        Total_Students=("Student_ID", "count"),
        Average_Percentage=("Percentage", "mean"),
        Average_Maths=("Maths_Marks", "mean"),
        Average_Physics=("Physics_Marks", "mean"),
        Average_Programming=("Programming_Marks", "mean")
    ).round(2)

    print("\nBranch-wise Performance Summary:")
    print(branch_summary)


    # Task 7.6 - Display attendance analysis findings

    print("\nAttendance Analysis Findings:")

    print("Average Attendance:",
        round(students["Attendance_Percentage"].mean(), 2), "%")

    print("Students with attendance below 75%:",
        len(students[students["Attendance_Percentage"] < 75]))

    print("Students with attendance above 90%:",
        len(students[students["Attendance_Percentage"] > 90]))

    print("Attendance and Percentage Correlation:",
        round(students["Attendance_Percentage"].corr(
            students["Percentage"]), 3))


    # Task 7.7 - Export cleaned dataset to new CSV

    students.to_csv("cleaned_student_record.csv", index=False)

    print("\nCleaned dataset exported successfully!")


    # Task 7.8 - Export student performance analysis to CSV

    performance_report = students[[
        "Student_ID",
        "Name",
        "Branch",
        "Maths_Marks",
        "Physics_Marks",
        "Programming_Marks",
        "Total_Marks",
        "Percentage"
    ]].copy()

    performance_report["Rank"] = performance_report["Percentage"].rank(
        ascending=False,
        method="dense"
    ).astype(int)

    performance_report = performance_report.sort_values("Rank")

    performance_report.to_csv("student_performance_analysis.csv", index=False)

    print("\nStudent performance analysis exported successfully!")


    # Task 7.9 - Export branch-wise analysis to CSV

    branch_summary.to_csv("branch_wise_analysis.csv")

    print("\nBranch-wise analysis exported successfully!")


    # Task 7.10 - Export attendance analysis to CSV

    attendance_report = students.groupby("Branch").agg(
        Total_Students=("Student_ID", "count"),
        Average_Attendance=("Attendance_Percentage", "mean"),
        Minimum_Attendance=("Attendance_Percentage", "min"),
        Maximum_Attendance=("Attendance_Percentage", "max")
    ).round(2)

    attendance_report.to_csv("attendance_analysis.csv")

    print("\nAttendance analysis exported successfully!")


    # Task 7.11 - Prepare final summary of findings

    best_student = students.loc[students["Percentage"].idxmax()]

    best_branch = students.groupby("Branch")["Percentage"].mean().idxmax()

    print("\n" + "=" * 50)
    print("       STUDENT PERFORMANCE ANALYTICS REPORT")
    print("=" * 50)

    print("\nTotal Students:", len(students))

    print("\nOverall Average Percentage:",
        round(students["Percentage"].mean(), 2), "%")

    print("Overall Average Attendance:",
        round(students["Attendance_Percentage"].mean(), 2), "%")

    print("\nTop Performing Student:",
        best_student["Name"])

    print("Highest Percentage:",
        best_student["Percentage"], "%")

    print("\nBest Performing Branch:", best_branch)

    print("Students Requiring Academic Support:",
        len(support_students))

    print("\nAnalysis completed successfully!")
    print("=" * 50)


# ============================================================
# END OF STUDENT DATA ANALYSIS PROJECT
# ============================================================


def run_menu():

    students = load_data()

    while True:

        print("\n====== STUDENT DATA ANALYSIS ======")
        print("1. Dataset Understanding")
        print("2. Data Cleaning")
        print("3. Statistical Analysis")
        print("4. Student Performance Analysis")
        print("5. Branch Analysis")
        print("6. Attendance Analysis")
        print("7. Final Reports")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            understand_data(students)

        elif choice == "2":
            students = clean_data(students)

        elif choice == "3":
            statistical_analysis(students)

        elif choice == "4":
            students = performance_analysis(students)

        elif choice == "5":
            branch_analysis(students)

        elif choice == "6":
            attendance_analysis(students)

        elif choice == "7":
            generate_reports(students)

        elif choice == "0":
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    run_menu()
