# Case Study 10: Multi-Criteria Internship Candidate Ranking

## 1. Problem Statement

Develop a Python program to evaluate and rank internship candidates based on technical skills, academic performance, communication skills, and project experience. Calculate a weighted score for each candidate and arrange them in descending order to identify the most suitable candidate.

## 2. Objectives

- Understand Python tuples and lists.
- Store candidate details using tuples.
- Apply weighted scoring techniques.
- Use arithmetic and comparison operators.
- Implement loops and conditional statements.
- Sort candidates based on their final scores.
- Identify the highest-ranked candidate.

## 3. Assumptions

1. The program evaluates five internship candidates.
2. Each candidate is evaluated using four criteria.
3. Every criterion is scored between 0 and 100.
4. Technical skills carry 40% weight.
5. Academic performance carries 25% weight.
6. Communication skills carry 20% weight.
7. Project experience carries 15% weight.
8. Candidates are ranked in descending order of their weighted scores.
9. A score of 75 or above is Highly Recommended.
10. A score of 60–74.99 is Recommended.
11. A score below 60 Needs Improvement.
12. These weights and classifications are educational assumptions, not official recruitment rules.

## 4. Algorithm

1. Start the program.
2. Define the evaluation weights.
3. Create an empty list to store candidate records.
4. Accept the names of five candidates.
5. Accept scores for all four evaluation criteria.
6. Validate that every score is between 0 and 100.
7. Store candidate information as tuples.
8. Calculate the weighted score for each candidate.
9. Store candidate names and final scores.
10. Sort candidates in descending order of their scores.
11. Assign ranks to candidates.
12. Display each candidate's rank, score, and recommendation status.
13. Display the top-ranked candidate.
14. Stop the program.

## 5. Flowchart

```mermaid id="tq5mxa"
flowchart TD
    A([Start]) --> B[Define evaluation weights]
    B --> C[Create candidate list]
    C --> D[Enter candidate details]
    D --> E[Validate scores]
    E --> F[Store details as tuple]
    F --> G{All candidates entered?}
    G -- No --> D
    G -- Yes --> H[Calculate weighted scores]
    H --> I[Store candidate and score]
    I --> J[Sort scores in descending order]
    J --> K[Assign candidate ranks]
    K --> L[Determine recommendation status]
    L --> M[Display ranking report]
    M --> N[Display top candidate]
    N --> O([Stop])
```

## 6. Pseudocode

```text id="5n1tne"
START

SET technical weight = 0.40
SET academic weight = 0.25
SET communication weight = 0.20
SET project weight = 0.15

CREATE empty candidate list

REPEAT 5 TIMES
    INPUT candidate name

    INPUT technical score
    INPUT academic score
    INPUT communication score
    INPUT project score

    VALIDATE each score between 0 and 100

    STORE candidate details as a tuple
END REPEAT

FOR each candidate
    CALCULATE weighted score
    STORE name and final score
END FOR

SORT candidates by score in descending order

FOR each ranked candidate
    ASSIGN rank

    IF score >= 75
        status = HIGHLY RECOMMENDED
    ELSE IF score >= 60
        status = RECOMMENDED
    ELSE
        status = NEEDS IMPROVEMENT
    END IF

    DISPLAY rank, name, score, and status
END FOR

DISPLAY top candidate

STOP
```

## 7. Python Source Code

**Python file:** `internship_candidate_ranking.py`

The complete Python source code is provided in the separate `.py` file in this folder.

The program uses:

- Tuples to store candidate details.
- Lists to manage candidate records.
- Loops to collect and process data.
- Conditional statements to validate scores.
- Arithmetic operators to calculate weighted scores.
- The `sort()` method to arrange candidates.
- The `enumerate()` function to assign ranks.

## 8. Test Cases

### Sample Test Data

| Candidate | Technical | Academic | Communication | Projects |
|---|---:|---:|---:|---:|
| Anu | 90 | 85 | 80 | 90 |
| Ravi | 75 | 80 | 70 | 75 |
| Kiran | 95 | 90 | 85 | 95 |
| Priya | 60 | 70 | 75 | 65 |
| Rahul | 50 | 55 | 60 | 50 |

### Expected Results

| Rank | Candidate | Weighted Score | Status |
|---:|---|---:|---|
| 1 | Kiran | 91.00 | Highly Recommended |
| 2 | Anu | 86.00 | Highly Recommended |
| 3 | Ravi | 75.25 | Highly Recommended |
| 4 | Priya | 66.25 | Recommended |
| 5 | Rahul | 53.75 | Needs Improvement |

### Additional Validation Tests

| Test | Input | Expected Result |
|---|---|---|
| 1 | Technical score = 105 | Invalid score; ask again |
| 2 | Academic score = -5 | Invalid score; ask again |
| 3 | Communication score = 0 | Accepted |
| 4 | Project score = 100 | Accepted |
| 5 | All scores = 50 | Final score = 50.00 |

### Expected Final Output

```text
========== CANDIDATE RANKING ==========

Rank       : 1
Candidate  : Kiran
Final Score: 91.00/100
Status     : Highly Recommended

Rank       : 2
Candidate  : Anu
Final Score: 86.00/100
Status     : Highly Recommended

Rank       : 3
Candidate  : Ravi
Final Score: 75.25/100
Status     : Highly Recommended

Rank       : 4
Candidate  : Priya
Final Score: 66.25/100
Status     : Recommended

Rank       : 5
Candidate  : Rahul
Final Score: 53.75/100
Status     : Needs Improvement

========== FINAL SELECTION ==========

Top Candidate : Kiran
Final Score   : 91.00/100
```

## 9. Output Screenshots

Insert your actual VS Code screenshots below:

1. **Screenshot 1:** Python source code in VS Code.
2. **Screenshot 2:** Entering candidate names and evaluation scores.
3. **Screenshot 3:** Candidate ranking report.
4. **Screenshot 4:** Final selection showing the top candidate.

**Note:** Capture screenshots after successfully executing the program. Do not use sample output as a substitute for actual screenshots.

## 10. Conclusion

The Multi-Criteria Internship Candidate Ranking program demonstrates how Python can be used to evaluate and rank candidates using multiple criteria. It applies tuples, lists, loops, conditional statements, arithmetic operations, and sorting techniques to calculate weighted scores and identify the highest-ranked candidate. This project provides practical experience in developing a basic candidate evaluation system.

## Student Details

- **Student Name:** ____________________
- **Roll Number:** ____________________
- **Branch:** ____________________
- **Year:** B.Tech – First Year
- **Subject:** Python Programming
- **Case Study Number:** 10