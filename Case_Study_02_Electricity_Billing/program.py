
# Case Study 02: Progressive Electricity Billing

print("=" * 55)
print("          PROGRESSIVE ELECTRICITY BILLING")
print("=" * 55)

# Electricity tariff details
FIXED_CHARGE = 50
SURCHARGE_RATE = 5
REBATE_RATE = 5
INCREASE_LIMIT = 20

month_names = ["Month 1", "Month 2", "Month 3"]
units_list = []
bill_list = []

# Collect electricity consumption
print("\nEnter electricity consumption for 3 months.")

for month in month_names:

    while True:
        units_input = input(
            "\nEnter units consumed in " + month + ": "
        )

        if units_input.isdigit():
            units = int(units_input)

            units_list.append(units)
            break

        else:
            print("Invalid input! Enter a positive whole number.")

# Calculate electricity bills
print("\n" + "=" * 55)
print("               MONTHLY BILL DETAILS")
print("=" * 55)

for i in range(3):

    units = units_list[i]

    # Calculate progressive energy charges
    if units <= 100:
        energy_charge = units * 1.50

    elif units <= 200:
        energy_charge = (100 * 1.50) + ((units - 100) * 2.50)

    else:
        energy_charge = (
            (100 * 1.50)
            + (100 * 2.50)
            + ((units - 200) * 4.00)
        )

    # Calculate fixed charge
    fixed = FIXED_CHARGE

    # Calculate surcharge and rebate
    surcharge = 0
    rebate = 0

    if units > 300:
        surcharge = energy_charge * SURCHARGE_RATE / 100

    elif units <= 100:
        rebate = energy_charge * REBATE_RATE / 100

    # Calculate final bill
    total_bill = energy_charge + fixed + surcharge - rebate

    bill_list.append(total_bill)

    # Display monthly bill
    print("\n", month_names[i])
    print("-" * 35)
    print("Units Consumed  :", units)
    print("Energy Charges  : Rs.", round(energy_charge, 2))
    print("Fixed Charges   : Rs.", fixed)
    print("Surcharge       : Rs.", round(surcharge, 2))
    print("Rebate          : Rs.", round(rebate, 2))
    print("Final Bill      : Rs.", round(total_bill, 2))

# Compare monthly bills
print("\n" + "=" * 55)
print("              MONTHLY BILL COMPARISON")
print("=" * 55)

for i in range(3):

    print(
        month_names[i],
        ": Rs.",
        round(bill_list[i], 2)
    )

    if i > 0:

        previous_bill = bill_list[i - 1]
        current_bill = bill_list[i]

        if current_bill > previous_bill:

            increase = (
                (current_bill - previous_bill)
                / previous_bill * 100
            )

            print("Bill Increase:", round(increase, 2), "%")

            if increase > INCREASE_LIMIT:
                print("Warning: Unusual bill increase detected!")

            else:
                print("Normal bill increase.")

        elif current_bill < previous_bill:
            print("Bill decreased compared to previous month.")

        else:
            print("Bill remains unchanged.")

# Calculate total expenditure
total_expense = sum(bill_list)

print("\n" + "=" * 55)
print("Total Electricity Expenditure: Rs.", round(total_expense, 2))
print("Average Monthly Bill: Rs.", round(total_expense / 3, 2))
print("=" * 55)

print("\nElectricity Billing Analysis Completed Successfully!")
