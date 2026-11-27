# CASE STUDY 02: PROGRESSIVE ELECTRICITY BILLING

## 1. Problem Statement

Develop a Python program to calculate electricity bills using multiple consumption slabs, fixed charges, surcharges, and rebates.

The program should accept electricity consumption for three months, calculate monthly bills, compare bills across different months, and identify unusual increases in electricity charges.

## 2. Objectives

- To understand progressive electricity billing.
- To implement conditional statements in Python.
- To use loops for repeated calculations.
- To perform arithmetic operations.
- To store monthly consumption and bills using lists.
- To compare electricity bills across multiple months.
- To identify unusual increases in electricity consumption charges.

## 3. Assumptions

1. Electricity consumption is entered in whole units.
2. The program accepts consumption for three months.
3. The first 100 units cost ₹1.50 per unit.
4. The next 100 units cost ₹2.50 per unit.
5. Consumption above 200 units costs ₹4.00 per unit.
6. Fixed charge is ₹50 per month.
7. A 5% surcharge is applied when consumption exceeds 300 units.
8. A 5% rebate is applied when consumption is 100 units or less.
9. An increase of more than 20% in the monthly bill is considered unusual.
10. All tariff values are assumed values for this case study.

## 4. Algorithm

1. Start the program.
2. Display the electricity billing system title.
3. Define fixed charges, surcharge rate, rebate rate, and increase threshold.
4. Create lists to store monthly consumption and electricity bills.
5. Accept electricity consumption for three months.
6. Validate the entered values.
7. Calculate energy charges according to consumption slabs.
8. Add the fixed charge.
9. Calculate the surcharge if consumption exceeds 300 units.
10. Calculate the rebate if consumption is 100 units or less.
11. Calculate the final electricity bill.
12. Store each monthly bill in a list.
13. Compare consecutive monthly bills.
14. Calculate the percentage increase or decrease.
15. Display a warning if the increase exceeds 20%.
16. Calculate total expenditure and average monthly bill.
17. Display the final billing summary.
18. Stop the program.

## 5. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Display Billing System]
    B --> C[Initialize Tariff Values]
    C --> D[Enter Monthly Units]
    D --> E{Valid Input?}
    E -->|No| F[Display Error Message]
    F --> D
    E -->|Yes| G[Calculate Slab Charges]
    G --> H[Add Fixed Charge]
    H --> I{Units Above 300?}
    I -->|Yes| J[Calculate 5% Surcharge]
    I -->|No| K{Units At Most 100?}
    J --> L[Calculate Final Bill]
    K -->|Yes| M[Calculate 5% Rebate]
    K -->|No| L
    M --> L
    L --> N[Store Monthly Bill]
    N --> O{All 3 Months Completed?}
    O -->|No| D
    O -->|Yes| P[Compare Monthly Bills]
    P --> Q{Increase Above 20%?}
    Q -->|Yes| R[Display Warning]
    Q -->|No| S[Display Normal Comparison]
    R --> T[Calculate Total and Average]
    S --> T
    T --> U[Display Final Summary]
    U --> V([Stop])
```

## 6. Pseudocode

```text
START

INITIALIZE fixed_charge = 50
INITIALIZE surcharge_rate = 5
INITIALIZE rebate_rate = 5
INITIALIZE increase_limit = 20

CREATE units_list
CREATE bill_list

FOR each of 3 months

    INPUT electricity units

    VALIDATE input

    IF units <= 100
        energy_charge = units * 1.50

    ELSE IF units <= 200
        energy_charge = 100 * 1.50
                        + (units - 100) * 2.50

    ELSE
        energy_charge = 100 * 1.50
                        + 100 * 2.50
                        + (units - 200) * 4.00
    END IF

    IF units > 300
        surcharge = energy_charge * 5 / 100

    ELSE IF units <= 100
        rebate = energy_charge * 5 / 100
    END IF

    total_bill = energy_charge
                 + fixed_charge
                 + surcharge
                 - rebate

    STORE total_bill

END FOR

COMPARE consecutive monthly bills

CALCULATE percentage changes

IF increase > 20
    DISPLAY unusual increase warning
END IF

CALCULATE total expenditure
CALCULATE average monthly bill

DISPLAY final summary

STOP
```

## 7. Python Source Code

**Python filename:** `progressive_electricity_billing.py`

The complete Python implementation is maintained in the same folder.

The program uses:
- Variables and constants
- Data types
- Arithmetic operators
- Conditional statements
- For loops and while loops
- Lists
- Input validation
- Percentage calculations

## 8. Test Cases

| Test | Month 1 | Month 2 | Month 3 | Expected Result |
|---|---:|---:|---:|---|
| 1 | 80 | 150 | 350 | Bills ₹164, ₹325, ₹1,100 |
| 2 | 50 | 75 | 100 | Rebate applied |
| 3 | 200 | 250 | 300 | Progressive slab calculation |
| 4 | 350 | 400 | 450 | Surcharge applied |
| 5 | 80 | abc | 150 | Invalid input rejected |

### Test Case 1: Normal Billing and Comparison

**Input:**

```text
80
150
350
```

**Expected Output:**

```text
Month 1
Units Consumed  : 80
Energy Charges  : Rs. 120.0
Fixed Charges   : Rs. 50
Surcharge       : Rs. 0
Rebate          : Rs. 6.0
Final Bill      : Rs. 164.0

Month 2
Units Consumed  : 150
Energy Charges  : Rs. 275.0
Fixed Charges   : Rs. 50
Surcharge       : Rs. 0
Rebate          : Rs. 0
Final Bill      : Rs. 325.0

Month 3
Units Consumed  : 350
Energy Charges  : Rs. 1000.0
Fixed Charges   : Rs. 50
Surcharge       : Rs. 50.0
Rebate          : Rs. 0
Final Bill      : Rs. 1100.0
```

**Final Summary:**

```text
Total Electricity Expenditure: Rs. 1589.0
Average Monthly Bill: Rs. 529.67

Electricity Billing Analysis Completed Successfully!
```

### Test Case 2: Rebate Validation

**Input:**

```text
50
75
100
```

**Expected Result:**

A 5% rebate is applied to all three monthly energy charges.

### Test Case 3: Progressive Slab Validation

**Input:**

```text
200
250
300
```

**Expected Result:**

The program calculates charges using the applicable progressive consumption slabs.

### Test Case 4: Surcharge Validation

**Input:**

```text
350
400
450
```

**Expected Result:**

A 5% surcharge is applied to all three monthly energy charges.

### Test Case 5: Invalid Input Validation

**Input:**

```text
80
abc
150
```

**Expected Result:**

```text
Invalid input! Enter a positive whole number.
```

## 9. Output Screenshots

Attach actual screenshots captured from VS Code after successful execution.

Required screenshots:

1. Screenshot 1 – Program execution and monthly inputs.
2. Screenshot 2 – Month-wise electricity bill calculations.
3. Screenshot 3 – Monthly bill comparison and unusual increase warnings.
4. Screenshot 4 – Final expenditure and average bill.
5. Screenshot 5 – Invalid input validation.

## 10. Conclusion

The Progressive Electricity Billing program was successfully designed using Python programming concepts.

The program calculates electricity charges using progressive consumption slabs, fixed charges, surcharges, and rebates. It also compares monthly bills and identifies unusual increases in electricity expenses.

Through this case study, practical knowledge of variables, operators, conditional statements, loops, lists, and input validation was developed.

---

## Student Details

- Name: [Your Name]
- Roll Number: [Your Roll Number]
- Branch: [Your Branch]
- Section: [Your Section]
- Course: Python Programming
- Assignment: Activity-Based Learning (ABL)
- Case Study Number: 02

**Institution:** Dr. RVR & NRI Institute of Technology