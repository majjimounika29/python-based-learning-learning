
# Case Study 04: Warehouse Inventory Reconciliation

print("=" * 55)
print("       WAREHOUSE INVENTORY RECONCILIATION")
print("=" * 55)

# Assumed project settings
NUMBER_OF_PRODUCTS = 4
TARGET_STOCK = 20

# Store product information
inventory = []

# Accept product details
for i in range(NUMBER_OF_PRODUCTS):
    print(f"\nEnter details for Product {i + 1}")

    name = input("Product name: ").strip()

    while name == "":
        print("Product name cannot be empty.")
        name = input("Enter product name again: ").strip()

    # Get opening stock
    while True:
        opening_input = input("Opening stock: ")
        if opening_input.isdigit():
            opening = int(opening_input)
            break
        print("Enter a valid non-negative whole number.")

    # Get incoming quantity
    while True:
        incoming_input = input("Incoming quantity: ")
        if incoming_input.isdigit():
            incoming = int(incoming_input)
            break
        print("Enter a valid non-negative whole number.")

    # Get dispatched quantity
    while True:
        dispatched_input = input("Dispatched quantity: ")

        if dispatched_input.isdigit():
            dispatched = int(dispatched_input)

            if dispatched <= opening + incoming:
                break

            print("Dispatched quantity cannot exceed available stock.")
        else:
            print("Enter a valid non-negative whole number.")

    # Get actual physical closing stock
    while True:
        closing_input = input("Physical closing stock: ")

        if closing_input.isdigit():
            closing = int(closing_input)
            break

        print("Enter a valid non-negative whole number.")

    # Calculate expected stock and discrepancy
    expected = opening + incoming - dispatched
    difference = closing - expected

    # Identify stock status
    if difference == 0:
        status = "Reconciled"
        shortage = 0
        excess = 0

    elif difference < 0:
        status = "Stock Shortage"
        shortage = abs(difference)
        excess = 0

    else:
        status = "Stock Excess"
        shortage = 0
        excess = difference

    # Calculate replenishment requirement
    replenishment = max(0, TARGET_STOCK - closing)

    # Store product details as a list
    inventory.append([
        name, opening, incoming, dispatched,
        expected, closing, difference,
        status, shortage, excess, replenishment
    ])

# Display final inventory report
print("\n" + "=" * 75)
print("                 INVENTORY RECONCILIATION REPORT")
print("=" * 75)

for item in inventory:
    print(f"\nProduct Name       : {item[0]}")
    print(f"Opening Stock      : {item[1]}")
    print(f"Incoming Quantity  : {item[2]}")
    print(f"Dispatched Quantity: {item[3]}")
    print(f"Expected Closing   : {item[4]}")
    print(f"Physical Closing   : {item[5]}")
    print(f"Discrepancy        : {item[6]}")
    print(f"Stock Status       : {item[7]}")
    print(f"Shortage Quantity  : {item[8]}")
    print(f"Excess Quantity    : {item[9]}")
    print(f"Replenishment Need : {item[10]}")

# Calculate overall summary
total_shortage = 0
total_excess = 0
total_replenishment = 0
reconciled_count = 0

for item in inventory:
    total_shortage += item[8]
    total_excess += item[9]
    total_replenishment += item[10]

    if item[7] == "Reconciled":
        reconciled_count += 1

print("\n" + "=" * 55)
print("                  FINAL SUMMARY")
print("=" * 55)

print("Total Products       :", NUMBER_OF_PRODUCTS)
print("Reconciled Products  :", reconciled_count)
print("Total Stock Shortage :", total_shortage)
print("Total Stock Excess   :", total_excess)
print("Total Replenishment  :", total_replenishment)

print("\nInventory reconciliation completed.")
