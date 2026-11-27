# Case Study 06: Student Marks Matrix Analysis

## 1. Problem Statement

Develop a Python program to store and analyse the marks of multiple students using a two-dimensional list (matrix). The program calculates student-wise totals and averages, performs subject-wise analysis, identifies the highest and lowest marks, and displays the class topper.

## 2. Objectives

- Accept student names and subject marks.
- Store marks using a two-dimensional list.
- Calculate each student's total marks.
- Calculate student-wise averages.
- Find the highest and lowest marks in each subject.
- Calculate subject-wise averages.
- Identify the class topper.
- Display a complete marks analysis report.

## 3. Assumptions

The following assumptions are used in this project:

- Number of students: 5.
- Number of subjects: 4.
- Subjects: Python, Mathematics, Physics, and Chemistry.
- Maximum marks per subject: 100.
- Minimum marks per subject: 0.
- Marks must be non-negative whole numbers.
- All students are evaluated in the same subjects.

### Calculation Formulas

**Student Total:**

Total = Sum of marks in all subjects

**Student Average:**

Average = Total Marks / Number of Subjects

**Subject Average:**

Subject Average = Sum of students' marks in that subject / Number of Students

**Class Topper:**

The student with the highest total marks is identified as the class topper.

## 4. Algorithm

1. Start the program.
2. Define the number of students and subjects.
3. Create an empty student names list.
4. Create an empty marks matrix.
5. Accept each student's name.
6. Accept marks for all four subjects.
7. Validate that marks are between 0 and 100.
8. Store each student's marks in a list.
9. Store all student marks in the two-dimensional matrix.
10. Calculate each student's total and average.
11. Display the complete marks matrix.
12. Calculate subject-wise highest, lowest, and average marks.
13. Identify the student with the highest total.
14. Display the topper's details.
15. Stop the program.

## 5. Flowchart

```mermaid id="marks06"
flowchart TD
    A([Start]) --> B[Define students and subjects]
    B --> C[Enter student name]
    C --> D[Enter subject marks]
    D --> E{Are marks valid?}
    E -- No --> D
    E -- Yes --> F[Store marks in matrix]
    F --> G{More students?}
    G -- Yes --> C
    G -- No --> H[Calculate student totals]
    H --> I[Calculate student averages]
    I --> J[Display marks matrix]
    J --> K[Perform subject-wise analysis]
    K --> L[Identify class topper]
    L --> M[Display final report]
    M --> N([Stop])
```

## 6. Pseudocode

```text
START

SET number_of_students = 5

SET subjects = Python, Mathematics, Physics, Chemistry

CREATE student_names list
CREATE marks_matrix

FOR each student:

    INPUT student name
    STORE student name

    CREATE empty student_marks list

    FOR each subject:

        INPUT marks

        VALIDATE marks between 0 and 100

        STORE marks in student_marks

    ADD student_marks to marks_matrix

FOR each student:

    CALCULATE total marks
    CALCULATE average marks

DISPLAY student marks matrix

FOR each subject:

    FIND highest marks
    FIND lowest marks
    CALCULATE subject average

FIND highest student total

DISPLAY class topper details

DISPLAY final analysis report

STOP
```

## 7. Python Source Code

**Python file name:** `student_marks_matrix_analysis.py`

The complete executable Python implementation is maintained in the above source file.

### Python Concepts Used

- Variables and data types
- Lists and two-dimensional lists
- Nested lists
- `for` and `while` loops
- Nested loops
- Conditional statements
- Functions such as `sum()`, `max()`, and `min()`
- Arithmetic operators
- Input validation

## 8. Test Cases

The following sample inputs are used to test the program.

| Student | Python | Mathematics | Physics | Chemistry |
|---|---:|---:|---:|---:|
| Anu | 85 | 90 | 80 | 88 |
| Ravi | 75 | 80 | 70 | 85 |
| Kiran | 95 | 92 | 90 | 96 |
| Priya | 80 | 85 | 88 | 82 |
| Rahul | 70 | 75 | 78 | 80 |

### Expected Student Analysis

| Student | Total | Average |
|---|---:|---:|
| Anu | 343 | 85.75 |
| Ravi | 310 | 77.50 |
| Kiran | 373 | 93.25 |
| Priya | 335 | 83.75 |
| Rahul | 303 | 75.75 |

### Expected Class Topper

```text
Student Name : Kiran
Total Marks  : 373
Average      : 93.25
```

### Additional Test Scenarios

| Test | Input Condition | Expected Result |
|---|---|---|
| 1 | Valid marks from 0 to 100 | Marks accepted |
| 2 | Marks entered as 105 | Invalid input |
| 3 | Negative marks | Invalid input |
| 4 | Alphabetic marks input | Invalid input |
| 5 | Student with highest total | Identified as topper |

## 9. Output Screenshots

Insert your actual screenshots after executing the program in VS Code.

Recommended screenshots:

1. Entering student names and marks.
2. Complete student marks matrix.
3. Student-wise total and average report.
4. Subject-wise highest and lowest marks.
5. Subject-wise average marks.
6. Class topper details.
7. Final analysis completion message.

## 10. Conclusion

The Student Marks Matrix Analysis program successfully stores and analyses student marks using Python two-dimensional lists.

It calculates student totals and averages, performs subject-wise analysis, and identifies the class topper.

This case study provides practical experience with Python lists, nested lists, loops, conditional statements, arithmetic operations, and input validation.

---

**Student Name:** ____________________

**Roll Number:** ____________________

**College Name:** ____________________

**Subject:** Python Programming

**Case Study Number:** 06