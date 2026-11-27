# Case Study 05: Student Timetable Conflict Detection

## 1. Problem Statement

Develop a Python program to detect timetable conflicts between classes. The program accepts the day, subject name, start time, and end time for multiple classes. It compares class timings and identifies overlapping periods occurring on the same day. It also displays conflict-free classes and generates a timetable summary.

## 2. Objectives

- Accept class details from the user.
- Store timetable information using lists.
- Convert time into minutes for easy comparison.
- Validate time inputs.
- Identify overlapping classes on the same day.
- Display conflicting and conflict-free classes.
- Generate a timetable summary.

## 3. Assumptions

The following assumptions are used in this project:

- Total number of classes: 5.
- Time format: 24-hour format (HH:MM).
- Class end time must be later than its start time.
- Classes on different days cannot conflict.
- Two classes conflict when their time periods overlap.
- Classes ending exactly when another class begins are not considered conflicting.

### Time Conversion Formula

Total Minutes = (Hours × 60) + Minutes

### Conflict Detection Condition

Two classes conflict when:

```text
Start1 < End2 AND Start2 < End1
```

Both classes must occur on the same day.

## 4. Algorithm

1. Start the program.
2. Set the number of classes to 5.
3. Create an empty timetable list.
4. Accept the day and subject name for each class.
5. Accept the start time and end time.
6. Validate the time format.
7. Convert the entered time into minutes.
8. Check that the end time is later than the start time.
9. Store all class details in the timetable list.
10. Compare every pair of classes using nested loops.
11. Check whether the classes occur on the same day.
12. Apply the overlapping-time condition.
13. Store and display all detected conflicts.
14. Display conflict-free classes.
15. Print the total number of classes and conflicts.
16. Stop the program.

## 5. Flowchart

```mermaid id="timetable05"
flowchart TD
    A([Start]) --> B[Set number of classes]
    B --> C[Enter day and subject]
    C --> D[Enter start and end times]
    D --> E{Are times valid?}
    E -- No --> D
    E -- Yes --> F[Convert times into minutes]
    F --> G[Store class details]
    G --> H{More classes?}
    H -- Yes --> C
    H -- No --> I[Compare class pairs]
    I --> J{Same day and overlapping?}
    J -- Yes --> K[Record conflict]
    J -- No --> L[Check next pair]
    K --> L
    L --> M{More pairs?}
    M -- Yes --> I
    M -- No --> N[Display conflict report]
    N --> O[Display conflict-free classes]
    O --> P([Stop])
```

## 6. Pseudocode

```text
START

SET NUMBER_OF_CLASSES = 5
CREATE empty timetable list

FOR each class:

    INPUT day
    INPUT subject
    INPUT start time
    INPUT end time

    VALIDATE time format

    CONVERT start time into minutes
    CONVERT end time into minutes

    IF end time <= start time:
        ASK for valid end time

    STORE class details

CREATE empty conflict list

FOR i from 0 to number of classes - 1:

    FOR j from i + 1 to number of classes - 1:

        IF both classes have the same day:

            IF start1 < end2 AND start2 < end1:

                RECORD timetable conflict

DISPLAY weekly timetable
DISPLAY conflict report
DISPLAY conflict-free classes

CALCULATE total classes
CALCULATE total conflicts
DISPLAY summary

STOP
```

## 7. Python Source Code

**Python file name:** `student_timetable_conflict.py`

The complete Python implementation is maintained in the above source file.

### Python