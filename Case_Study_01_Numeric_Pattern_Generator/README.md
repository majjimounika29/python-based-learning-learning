# CASE STUDY 01: ADVANCED NUMERIC PATTERN GENERATOR

## 1. Problem Statement

Develop a Python program to generate two types of diamond patterns:
1. Hollow Diamond Pattern
2. Symmetric Number Diamond

The program should accept the user's choice and number of rows, validate the inputs, and generate the required pattern using loops and conditional statements. It should also handle invalid inputs appropriately.

## 2. Objectives

- To understand nested loops in Python.
- To generate diamond patterns using numbers and symbols.
- To implement conditional statements.
- To perform input validation.
- To understand string operations and repetition.
- To develop logical and computational thinking skills.

## 3. Assumptions

1. The user must select either option 1 or option 2.
2. The number of rows must be between 2 and 10.
3. Only whole-number inputs are accepted for the number of rows.
4. Invalid choices and dimensions must display appropriate error messages.
5. The program generates symmetrical diamond patterns.

## 4. Algorithm

1. Start the program.
2. Display the program title.
3. Display two pattern choices.
4. Accept the user's choice.
5. Check whether the choice is valid.
6. Accept the number of rows.
7. Validate the entered number.
8. Check whether the number of rows is between 2 and 10.
9. Generate the upper half of the diamond using a loop.
10. Generate the lower half of the diamond using another loop.
11. Display the generated pattern.
12. Display a success message.
13. Stop the program.

## 5. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Display Pattern Menu]
    B --> C[Enter Choice]
    C --> D{Choice Valid?}
    D -->|No| E[Display Invalid Choice]
    E --> K([Stop])
    D -->|Yes| F[Enter Number of Rows]
    F --> G{Valid Integer?}
    G -->|No| H[Display Invalid Input]
    H --> K
    G -->|Yes| I{Rows Between 2 and 10?}
    I -->|No| J[Display Range Error]
    J --> K
    I -->|Yes| L[Generate Upper Diamond]
    L --> M[Generate Lower Diamond]
    M --> N[Display Pattern]
    N --> O[Display Success Message]
    O --> K
```

## 6. Pseudocode

```text
START

DISPLAY program title
DISPLAY pattern choices

INPUT choice

IF choice is 1 OR 2 THEN

    INPUT rows

    IF rows is a valid integer THEN

        IF rows >= 2 AND rows <= 10 THEN

            FOR i from 1 to rows
                Generate upper half
            END FOR

            FOR i from rows-1 down to 1
                Generate lower half
            END FOR

            DISPLAY success message

        ELSE
            DISPLAY invalid row range
        END IF

    ELSE
        DISPLAY invalid number
    END IF

ELSE
    DISPLAY invalid choice
END IF

STOP
```

## 7. Python Source Code

**Python filename:** `numeric_pattern_generator.py`

The complete executable Python source code is maintained separately in this folder.

## 8. Test Cases

| Test | Choice | Rows | Expected Result |
|---|---:|---:|---|
| 1 | 1 | 4 | Hollow diamond generated |
| 2 | 2 | 4 | Number diamond generated |
| 3 | 1 | 1 | Invalid row range message |
| 4 | 3 | 4 | Invalid choice message |
| 5 | 2 | abc | Invalid whole number message |

### Test Case 1: Hollow Diamond

**Input:**
```text
1
4
```

**Expected Output:**
```text
   *
  * *
 *   *
*     *
 *   *
  * *
   *
```

### Test Case 2: Symmetric Number Diamond

**Input:**
```text
2
4
```

**Expected Output:**
```text
   1
  121
 12321
1234321
 12321
  121
   1
```

### Test Case 3: Invalid Row Count

**Input:**
```text
1
1
```

**Expected Output:**
```text
Invalid input!
Please enter rows between 2 and 10.
```

## 9. Output Screenshots

Attach the actual screenshots captured from VS Code after executing the program.

- Screenshot 1: Hollow Diamond Pattern.
- Screenshot 2: Symmetric Number Diamond.
- Screenshot 3: Invalid Row Count.
- Screenshot 4: Invalid Choice.

## 10. Conclusion

The Advanced Numeric Pattern Generator was developed using Python programming concepts such as variables, data types, conditional statements, loops, nested loops, and string operations.

The program successfully generates hollow diamond and symmetric numerical diamond patterns based on user input. It also validates the input and displays appropriate error messages for invalid entries.

Through this case study, practical knowledge of Python programming, logical thinking, and pattern generation was developed.

---

**Student Details**

- Name: [Your Name]
- Roll Number: [Your Roll Number]
- Branch: [Your Branch]
- Section: [Your Section]
- Course: Python Programming
- Assignment: Activity-Based Learning (ABL)
- Case Study Number: 01

**Institution:** Dr. RVR & NRI Institute of Technology