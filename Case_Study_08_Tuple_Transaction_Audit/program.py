
# Case Study 08: Tuple-Based Transaction Audit

print("===== TUPLE-BASED TRANSACTION AUDIT =====")

# Each transaction is stored as a tuple:
# (Transaction ID, Account Holder, Type, Amount)

transactions = []

number = 5

print("\nEnter details of 5 transactions:")

for i in range(number):
    print(f"\nTransaction {i + 1}")

    transaction_id = input("Transaction ID: ").strip()
    account = input("Account holder: ").strip()
    transaction_type = input("Type (deposit/withdrawal): ").lower()
    amount = float(input("Amount: "))

    record = (transaction_id, account, transaction_type, amount)
    transactions.append(record)

# Initial account balance
balance = 10000

valid_count = 0
invalid_count = 0
total_deposits = 0
total_withdrawals = 0
seen_ids = []

print("\n========== AUDIT REPORT ==========")

for transaction in transactions:
    transaction_id, account, transaction_type, amount = transaction

    print(f"\nTransaction ID: {transaction_id}")
    print(f"Account Holder: {account}")
    print(f"Type: {transaction_type}")
    print(f"Amount: Rs. {amount:.2f}")

    if transaction_id in seen_ids:
        print("Status: INVALID - Duplicate transaction ID")
        invalid_count += 1
        continue

    seen_ids.append(transaction_id)

    if amount <= 0:
        print("Status: INVALID - Amount must be positive")
        invalid_count += 1
        continue

    if transaction_type == "deposit":
        balance += amount
        total_deposits += amount
        valid_count += 1
        print("Status: VALID - Deposit recorded")

    elif transaction_type == "withdrawal":
        if amount > balance:
            print("Status: INVALID - Insufficient balance")
            invalid_count += 1
        else:
            balance -= amount
            total_withdrawals += amount
            valid_count += 1
            print("Status: VALID - Withdrawal recorded")

    else:
        print("Status: INVALID - Unknown transaction type")
        invalid_count += 1

print("\n========== FINAL SUMMARY ==========")
print(f"Valid Transactions   : {valid_count}")
print(f"Invalid Transactions : {invalid_count}")
print(f"Total Deposits       : Rs. {total_deposits:.2f}")
print(f"Total Withdrawals    : Rs. {total_withdrawals:.2f}")
print(f"Final Account Balance: Rs. {balance:.2f}")

print("\nAudit completed successfully.")
