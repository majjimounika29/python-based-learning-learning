# Case Study 08: Tuple-Based Transaction Audit

## 1. Problem Statement

Develop a Python program to store and audit bank transactions using tuples. The program identifies duplicate transaction IDs, invalid transaction amounts, insufficient-balance withdrawals, and calculates the final account balance.

## 2. Objectives

- Understand tuple creation and tuple unpacking.
- Store transaction details using tuples.
- Apply conditional statements and loops.
- Identify duplicate transaction IDs.
- Validate deposits and withdrawals.
- Calculate the final account balance.

## 3. Assumptions

1. The program processes five transactions.
2. The initial account balance is ₹10,000.
3. Each transaction contains an ID, account holder, transaction type, and amount.
4. Transaction types are deposit and withdrawal.
5. Transaction amounts must be positive.
6. Duplicate transaction IDs are rejected.
7. Withdrawals greater than the available balance are rejected.
8. This is an educational simulation, not a real banking system.

## 4. Algorithm

1. Start the program.
2. Initialize the account balance to ₹10,000.
3. Create an empty list to store transactions.
4. Accept five transaction records from the user.
5. Store each record as a tuple.
6. Read each transaction using tuple unpacking.
7. Check for duplicate transaction IDs.
8. Validate the transaction amount and type.
9. Check the available balance for withdrawals.
10. Update the balance and transaction totals for valid transactions.
11. Display the audit report and final summary.
12. Stop the program.

## 5. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Initialize balance and transaction list]
    B --> C[Enter transaction details]
    C --> D[Store details as tuple]
    D --> E{All transactions entered?}
    E -- No --> C
    E -- Yes --> F[Read transaction tuple]
    F --> G{Duplicate ID?}
    G -- Yes --> H[Mark invalid]
    G -- No --> I{Amount positive?}
    I -- No --> H
    I -- Yes --> J{Valid transaction type?}
    J -- No --> H
    J -- Yes --> K{Withdrawal?}
    K -- Yes --> L{Sufficient balance?}
    L -- No --> H
    L -- Yes --> M[Update balance and totals]
    K -- No --> M
    H --> N{More transactions?}
    M --> N
    N -- Yes --> F
    N -- No --> O[Display audit summary]
    O --> P([Stop])
```

## 6. Pseudocode

```text
START

SET balance = 10000
CREATE empty transaction list

REPEAT 5 TIMES
    INPUT transaction ID
    INPUT account holder
    INPUT transaction type
    INPUT amount
    STORE details as a tuple
END REPEAT

FOR each transaction
    UNPACK tuple values

    IF transaction ID already exists
        DISPLAY duplicate ID error
    ELSE
        ADD ID to seen IDs

        IF amount <= 0
            DISPLAY invalid amount
        ELSE IF type is deposit
            ADD amount to balance
            UPDATE deposit total
        ELSE IF type is withdrawal
            IF amount > balance
                DISPLAY insufficient balance
            ELSE
                SUBTRACT amount from balance
                UPDATE withdrawal total
            END IF
        ELSE
            DISPLAY invalid transaction type
        END IF
    END IF
END FOR

DISPLAY valid and invalid transaction counts
DISPLAY total deposits and withdrawals
DISPLAY final balance

STOP
```

## 7. Python Source Code

**Python file:** `tuple_transaction_audit.py`

The complete Python source code is provided in the separate `.py` file in this folder.

## 8. Test Cases

| Test | Input / Condition | Expected Result |
|---|---|---|
| 1 | Deposit ₹2,000 | Valid transaction |
| 2 | Withdrawal ₹1,500 | Valid transaction |
| 3 | Withdrawal ₹15,000 | Invalid – Insufficient balance |
| 4 | Duplicate ID T102 | Invalid – Duplicate transaction ID |
| 5 | Deposit ₹500 | Valid transaction |

### Sample Test Data

| ID | Account Holder | Type | Amount |
|---|---|---|---:|
| T101 | Anu | Deposit |