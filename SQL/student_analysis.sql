
-- ============================================================
-- PROJECT: STUDENT RECORD MANAGER
-- MODULE: SQL DATA ANALYSIS
-- DATABASE: student_analytics
-- TABLE: student_records
-- MYSQL VERSION: 8.0+
-- ============================================================

USE student_analytics;


-- ============================================================
-- SECTION 1: DATABASE AND TABLE OVERVIEW
-- Purpose: Understand the database and inspect the dataset.
-- ============================================================

-- 1.1 Show available tables
SHOW TABLES;

-- 1.2 Check the table structure and column data types
DESCRIBE student_records;

-- 1.3 Count total student records
SELECT
    COUNT(*) AS Total_Students
FROM student_records;

-- 1.4 Preview the first 10 student records
SELECT *
FROM student_records
LIMIT 10;


-- ============================================================
-- SECTION 2: DATA QUALITY AND VALIDATION
-- Purpose: Check missing values, duplicate IDs and invalid data.
-- ============================================================

-- 2.1 Check total records, unique IDs and duplicate occurrences
SELECT
    COUNT(*) AS Total_Students,
    COUNT(DISTINCT Student_ID) AS Unique_Student_IDs,
    COUNT(*) - COUNT(DISTINCT Student_ID) AS Duplicate_ID_Count
FROM student_records;

-- 2.2 Identify duplicate student IDs
-- An empty result means no duplicate IDs were found.
SELECT
    Student_ID,
    COUNT(*) AS ID_Count
FROM student_records
GROUP BY Student_ID
HAVING COUNT(*) > 1;

-- 2.3 Check missing values in important columns
SELECT
    SUM(Student_ID IS NULL) AS Missing_ID,
    SUM(Name IS NULL) AS Missing_Name,
    SUM(Branch IS NULL) AS Missing_Branch,
    SUM(Semester IS NULL) AS Missing_Semester,
    SUM(Attendance_Percentage IS NULL) AS Missing_Attendance,
    SUM(Maths_Marks IS NULL) AS Missing_Maths,
    SUM(Physics_Marks IS NULL) AS Missing_Physics,
    SUM(Programming_Marks IS NULL) AS Missing_Programming,
    SUM(Total_Marks IS NULL) AS Missing_Total_Marks,
    SUM(Percentage IS NULL) AS Missing_Percentage
FROM student_records;

-- 2.4 Display records containing invalid numerical values
-- Attendance, marks and percentage should be between 0 and 100.
SELECT *
FROM student_records
WHERE
    Attendance_Percentage < 0
    OR Attendance_Percentage > 100
    OR Maths_Marks < 0
    OR Maths_Marks > 100
    OR Physics_Marks < 0
    OR Physics_Marks > 100
    OR Programming_Marks < 0
    OR Programming_Marks > 100
    OR Percentage < 0
    OR Percentage > 100;

-- 2.5 Count records containing invalid numerical values
SELECT
    Student_ID,
    Name,
    Maths_Marks,
    Physics_Marks,
    Programming_Marks,
    Total_Marks,
    Percentage

FROM student_records

WHERE
    Total_Marks <> (
        Maths_Marks + Physics_Marks + Programming_Marks
    )

    OR Percentage <> ROUND(Total_Marks / 3, 2);


-- ============================================================
-- SECTION 3: BASIC STUDENT ANALYSIS
-- Purpose: Explore student distribution and performance.
-- ============================================================

-- 3.1 Count students in each branch
SELECT
    Branch,
    COUNT(*) AS Student_Count
FROM student_records
GROUP BY Branch
ORDER BY Student_Count DESC;

-- 3.2 Display students branch-wise, highest percentage first
SELECT
    Student_ID,
    Name,
    Branch,
    Semester,
    Percentage
FROM student_records
ORDER BY Branch, Percentage DESC;

-- 3.3 Identify the top 10 performing students
SELECT
    Student_ID,
    Name,
    Branch,
    Percentage
FROM student_records
ORDER BY Percentage DESC
LIMIT 10;

-- 3.4 Identify the bottom 10 performing students
SELECT
    Student_ID,
    Name,
    Branch,
    Percentage
FROM student_records
ORDER BY Percentage ASC
LIMIT 10;

-- 3.5 Find students scoring above 80%
SELECT
    Student_ID,
    Name,
    Branch,
    Percentage
FROM student_records
WHERE Percentage > 80
ORDER BY Percentage DESC;

-- 3.6 Find students scoring below 50%
SELECT
    Student_ID,
    Name,
    Branch,
    Percentage
FROM student_records
WHERE Percentage < 50
ORDER BY Percentage ASC;


-- ============================================================
-- SECTION 4: SUBJECT-WISE PERFORMANCE ANALYSIS
-- Purpose: Analyse Maths, Physics and Programming marks.
-- ============================================================

-- 4.1 Calculate average marks in each subject
SELECT
    AVG(Maths_Marks) AS Average_Maths,
    AVG(Physics_Marks) AS Average_Physics,
    AVG(Programming_Marks) AS Average_Programming
FROM student_records;

-- 4.2 Find highest and lowest marks in each subject
SELECT
    MAX(Maths_Marks) AS Highest_Maths,
    MIN(Maths_Marks) AS Lowest_Maths,
    MAX(Physics_Marks) AS Highest_Physics,
    MIN(Physics_Marks) AS Lowest_Physics,
    MAX(Programming_Marks) AS Highest_Programming,
    MIN(Programming_Marks) AS Lowest_Programming
FROM student_records;

-- 4.3 Calculate average subject marks branch-wise
SELECT
    Branch,
    AVG(Maths_Marks) AS Average_Maths,
    AVG(Physics_Marks) AS Average_Physics,
    AVG(Programming_Marks) AS Average_Programming
FROM student_records
GROUP BY Branch
ORDER BY Branch;

-- 4.4 Find branches ordered by average percentage
SELECT
    Branch,
    AVG(Percentage) AS Average_Percentage
FROM student_records
GROUP BY Branch
ORDER BY Average_Percentage DESC;


-- ============================================================
-- SECTION 5: ATTENDANCE ANALYSIS
-- Purpose: Explore attendance patterns and their relationship
--          with student performance.
-- ============================================================

-- 5.1 Find students with attendance below 75%
SELECT
    Student_ID,
    Name,
    Branch,
    Attendance_Percentage,
    Percentage
FROM student_records
WHERE Attendance_Percentage < 75
ORDER BY Attendance_Percentage ASC;

-- 5.2 Find students with attendance above 90%
SELECT
    Name,
    Branch,
    Attendance_Percentage,
    Percentage
FROM student_records
WHERE Attendance_Percentage > 90
ORDER BY Attendance_Percentage DESC;

-- 5.3 Group students by attendance range and calculate
--     the average academic percentage in each group.
SELECT
    CASE
        WHEN Attendance_Percentage IS NULL THEN 'Missing Data'
        WHEN Attendance_Percentage < 60 THEN 'Below 60%'
        WHEN Attendance_Percentage < 75 THEN '60% to <75%'
        WHEN Attendance_Percentage < 90 THEN '75% to <90%'
        ELSE '90% and Above'
    END AS Attendance_Group,

    COUNT(*) AS Total_Students,
    ROUND(AVG(Percentage), 2) AS Average_Percentage

FROM student_records
GROUP BY Attendance_Group
ORDER BY Average_Percentage DESC;


-- ============================================================
-- SECTION 6: STUDENT PERFORMANCE CATEGORIES
-- Purpose: Classify students and identify those who may
--          require academic support.
-- ============================================================

-- 6.1 Assign a performance category to each student
SELECT
    Student_ID,
    Name,
    Branch,
    Percentage,

    CASE
        WHEN Percentage IS NULL THEN 'Missing Data'
        WHEN Percentage >= 90 THEN 'Excellent'
        WHEN Percentage >= 80 THEN 'Very Good'
        WHEN Percentage >= 70 THEN 'Good'
        WHEN Percentage >= 60 THEN 'Average'
        ELSE 'Needs Improvement'
    END AS Performance_Category

FROM student_records
ORDER BY Percentage DESC;

-- 6.2 Count students in each performance category
SELECT
    Student_ID,
    Name,
    Branch,
    Attendance_Percentage,
    Percentage,

    CASE
        WHEN Percentage IS NULL
             OR Attendance_Percentage IS NULL
            THEN 'Incomplete Data'

        WHEN Percentage < 60
             OR Attendance_Percentage < 75
            THEN 'Needs Academic Support'

        ELSE 'No Immediate Support Required'
    END AS Support_Status

FROM student_records
ORDER BY Support_Status, Percentage ASC;

-- 6.3 Identify students who may need academic support
--     Students qualify if their percentage is below 60
--     OR their attendance is below 75%.
SELECT
    Student_ID,
    Name,
    Branch,
    Attendance_Percentage,
    Maths_Marks,
    Physics_Marks,
    Programming_Marks,
    Percentage
FROM student_records
WHERE
    Percentage < 60
    OR Attendance_Percentage < 75
ORDER BY Percentage ASC;


-- ============================================================
-- SECTION 7: ADVANCED SQL ANALYSIS
-- Purpose: Apply CTEs, JOINs, window functions and subqueries.
-- ============================================================

-- 7.1 Compare each student's percentage with their
--     respective branch average using a CTE and JOIN.
WITH Branch_Averages AS (
    SELECT
        Branch,
        AVG(Percentage) AS Average_Percentage
    FROM student_records
    GROUP BY Branch
)
SELECT
    s.Student_ID,
    s.Name,
    s.Branch,
    s.Percentage,
    b.Average_Percentage,
    CASE
        WHEN s.Percentage > b.Average_Percentage
            THEN 'Above Branch Average'
        WHEN s.Percentage < b.Average_Percentage
            THEN 'Below Branch Average'
        ELSE 'Equal to Branch Average'
    END AS Performance_Comparison
FROM student_records AS s
JOIN Branch_Averages AS b
    ON s.Branch = b.Branch
ORDER BY s.Branch, s.Percentage DESC;


-- 7.2 Rank students within their respective branches
--     using the RANK() window function.
SELECT
    Student_ID,
    Name,
    Branch,
    Percentage,
    RANK() OVER (
        PARTITION BY Branch
        ORDER BY Percentage DESC
    ) AS Branch_Rank
FROM student_records
ORDER BY Branch, Branch_Rank;


-- 7.3 Find students scoring above the overall class average
--     using a scalar subquery.
SELECT
    Student_ID,
    Name,
    Branch,
    Percentage
FROM student_records
WHERE Percentage > (
    SELECT AVG(Percentage)
    FROM student_records
)
ORDER BY Percentage DESC;


-- 7.4 Find students scoring above their own branch average
--     using a correlated subquery.
SELECT
    s.Student_ID,
    s.Name,
    s.Branch,
    s.Percentage
FROM student_records AS s
WHERE s.Percentage > (
    SELECT AVG(b.Percentage)
    FROM student_records AS b
    WHERE b.Branch = s.Branch
)
ORDER BY s.Branch, s.Percentage DESC;


-- ============================================================
-- END OF STUDENT RECORD MANAGER SQL ANALYSIS
-- ============================================================
