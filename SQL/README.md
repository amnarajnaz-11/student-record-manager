# SQL – Student Record Manager

## Overview

This module uses MySQL to store, validate and analyse student academic records from the Student Record Manager project.

The dataset contains 60 student records with information about student IDs, names, branches, semesters, attendance, subject marks, total marks and overall percentages.

## Tools Used

- MySQL 8.0
- MySQL Workbench
- SQL

## Database Structure

**Database:** `student_analytics`

**Table:** `student_records`

The table contains the following columns:

| Column | Description |
|---|---|
| Student_ID | Unique student identifier |
| Name | Student name |
| Branch | Academic branch |
| Semester | Current semester |
| Attendance_Percentage | Attendance percentage |
| Maths_Marks | Mathematics marks |
| Physics_Marks | Physics marks |
| Programming_Marks | Programming marks |
| Total_Marks | Total marks |
| Percentage | Overall academic percentage |

## SQL Concepts Applied

- SELECT, WHERE and ORDER BY
- Aggregate functions: COUNT, AVG, MIN and MAX
- GROUP BY and HAVING
- CASE statements
- Data validation and duplicate checking
- Subqueries and correlated subqueries
- Common Table Expressions (CTEs)
- JOIN operations
- Window functions using RANK()

## Analysis Performed

1. Student distribution across branches.
2. Identification of top and bottom-performing students.
3. Subject-wise average, highest and lowest marks.
4. Branch-wise academic performance.
5. Attendance-based performance analysis.
6. Student performance categorisation.
7. Identification of students who may need academic support.
8. Comparison of student performance against branch averages.
9. Ranking students within their respective branches.
10. Comparison against the overall class average.

## Data Quality Checks

The dataset was checked for:

- Missing values.
- Duplicate student IDs.
- Invalid attendance values.
- Invalid subject marks.
- Invalid overall percentages.

The initial validation checks were completed successfully on the 60-record dataset.

## Project Objective

The objective of this module is to apply SQL concepts to a practical student dataset, develop analytical queries and extract meaningful insights about academic performance.

## Author's Learning Journey

This SQL module is part of the Student Record Manager project, which progresses through Python, NumPy, Pandas and SQL, with Power BI planned as a later stage.
