# Case Study 03: Examination Result and Grace-Mark Validation

## 1. Problem Statement

Develop a Python program to calculate and validate a student's examination results. The program accepts marks in five subjects, checks whether the student has passed or failed in each subject, applies grace marks when eligible, and displays the total marks, percentage, and final result classification.

## 2. Objectives

- Accept marks for five subjects from the user.
- Validate the entered marks.
- Identify failed subjects.
- Apply grace marks according to the assumed eligibility rules.
- Calculate total marks and percentage.
- Display the final result and classification.

## 3. Assumptions

The following rules are assumed for this educational case study:

- Number of subjects: 5.
- Maximum marks per subject: 100.
- Minimum passing marks: 35.
- Grace marks: Up to 5 marks.
- Grace marks are applied only when exactly one subject is failed and the shortage is 5 marks or less.
- A student must pass all subjects to receive an overall PASS.

### Result Classification

| Percentage | Classification |
|---|---|
| 75% and above | Distinction |
| 60% to below 75% | First Class |
| 50% to below 60% | Second Class |
| 35% to below 50% | Pass |
| Below 35% | Fail |

*Note: These grace-mark rules and classification thresholds are assumptions for this project. They are not claimed to be official college examination rules.*

## 4. Algorithm

1. Start the program.
2. Define the five subject names.
3. Set the maximum marks to 100 and pass marks to 35.
4. Accept marks for each subject.
5. Validate that each mark is a whole number between 0 and 100.
6. Identify the subjects in which the student has failed.
7. Check grace-mark eligibility.
8. If exactly one subject is failed and the shortage is at most 5 marks, apply the required grace marks.
9. Calculate the total marks.
10. Calculate the percentage.
11. Determine the result classification.
12. Display subject-wise marks, grace marks, total, percentage, and final result.
13. Stop.

## 5. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Define subjects and rules]
    B --> C[Enter marks for five subjects]
    C --> D{Are all marks valid?}
    D -- No --> C
    D -- Yes --> E[Identify failed subjects]
    E --> F{Exactly one failed subject?}
    F -- No --> J[Calculate total and percentage]
    F -- Yes --> G{Shortage is 5 marks or less?}
    G -- Yes --> H[Apply required grace marks]
    G -- No --> J
    H --> J
    J --> K[Determine classification]
    K --> L[Display examination result]
    L --> M([Stop])
```

## 6. Pseudocode

```text
START

SET subjects = Python, Mathematics, Physics, Chemistry, English
SET pass_marks = 35

FOR each subject:
    INPUT marks
    VALIDATE marks between 0 and 100

IDENTIFY failed subjects

IF exactly one subject is failed:
    CALCULATE shortage

    IF shortage <= 5:
        APPLY grace marks

CALCULATE total marks
CALCULATE percentage

IF all subjects are passed:
    DETERMINE classification
    DISPLAY PASS
ELSE:
    DISPLAY FAIL

DISPLAY subject-wise marks
DISPLAY total and percentage

STOP
```

## 7. Python Source Code

**File name:** `examination_result_validation.py`

The complete Python implementation is maintained in the above source file.

## 8. Test Cases

| Test | Input Marks (Python, Maths, Physics, Chemistry, English) | Expected Result |
|---|---|---|
| 1 | 80, 32, 75, 85, 90 | 3 grace marks; PASS |
| 2 | 80, 25, 75, 85, 90 | FAIL; no grace marks |
| 3 | 80, 30, 25, 85, 90 | FAIL; two subjects failed |
| 4 | 90, 85, 80, 95, 88 | PASS; Distinction |
| 5 | 120 or alphabetic input | Invalid input; ask again |

### Expected Output for Test Case 1

```text
Subject-wise Result:
Python: 80
Mathematics: 35 (Grace Marks Applied: 3)
Physics: 75
Chemistry: 85
English: 90

Total Marks: 365 / 500
Percentage: 73.00%
Classification: First Class
Final Result: PASS
```

## 9. Output Screenshots

Insert your actual screenshots after running the program in VS Code.

Recommended screenshots:

1. Successful result with grace marks applied.
2. Result showing failure due to insufficient marks.
3. Result showing two failed subjects.
4. Result showing Distinction.
5. Invalid input validation.

## 10. Conclusion

The Examination Result and Grace-Mark Validation program successfully demonstrates the use of Python variables, lists, loops, conditional statements, input validation, arithmetic operations, and decision-making.

It calculates student results, checks grace-mark eligibility, and displays the final examination status. This case study improves understanding of how Python programming can be used to solve practical examination-related problems.

---

**Student Name:** ____________________

**Roll Number:** ____________________

**College Name:** ____________________

**Subject:** Python Programming

**Case Study Number:** 03