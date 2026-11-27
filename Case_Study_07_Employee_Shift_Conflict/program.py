
# Case Study 07: Tuple-Based Employee Shift Conflict Detection

print("=" * 65)
print("       EMPLOYEE SHIFT CONFLICT DETECTION")
print("=" * 65)

NUMBER_OF_EMPLOYEES = 5

employee_shifts = []


# Convert HH:MM into minutes
def convert_to_minutes(time_text):

    parts = time_text.split(":")

    if len(parts) != 2:
        return None

    if not parts[0].isdigit() or not parts[1].isdigit():
        return None

    hours = int(parts[0])
    minutes = int(parts[1])

    if hours < 0 or hours > 23:
        return None

    if minutes < 0 or minutes > 59:
        return None

    return hours * 60 + minutes


# Collect employee shift details
for i in range(NUMBER_OF_EMPLOYEES):

    print(f"\nEnter details for Employee {i + 1}")

    name = input("Employee name: ").strip()

    while name == "":
        print("Name cannot be empty.")
        name = input("Enter employee name again: ").strip()

    day = input("Working day: ").strip().capitalize()

    while day == "":
        print("Day cannot be empty.")
        day = input("Enter working day again: ").strip().capitalize()

    # Validate shift start time
    while True:

        start_text = input("Shift start time (HH:MM): ")
        start = convert_to_minutes(start_text)

        if start is not None:
            break

        print("Invalid time. Use HH:MM format.")

    # Validate shift end time
    while True:

        end_text = input("Shift end time (HH:MM): ")
        end = convert_to_minutes(end_text)

        if end is not None and end > start:
            break

        print("End time must be later than start time.")

    # Store each employee shift as a tuple
    employee_shifts.append(
        (name, day, start, end, start_text, end_text)
    )


# Detect shift conflicts
conflicts = []
employees_with_conflicts = []

for i in range(len(employee_shifts)):

    for j in range(i + 1, len(employee_shifts)):

        first = employee_shifts[i]
        second = employee_shifts[j]

        # Compare shifts on the same day
        if first[1].lower() == second[1].lower():

            # Check overlapping time periods
            if first[2] < second[3] and second[2] < first[3]:

                conflicts.append((first, second))

                employees_with_conflicts.append(first[0])
                employees_with_conflicts.append(second[0])


# Display all employee shifts
print("\n" + "=" * 65)
print("                    EMPLOYEE SHIFT LIST")
print("=" * 65)

for shift in employee_shifts:

    print(
        f"{shift[0]:15} | {shift[1]:12} | "
        f"{shift[4]} - {shift[5]}"
    )


# Display conflict report
print("\n" + "=" * 65)
print("                    SHIFT CONFLICT REPORT")
print("=" * 65)

if len(conflicts) == 0:

    print("No shift conflicts found.")

else:

    for number, conflict in enumerate(conflicts, start=1):

        first = conflict[0]
        second = conflict[1]

        print(f"\nConflict {number}:")
        print("Day:", first[1])

        print(
            f"{first[0]} ({first[4]} - {first[5]})"
        )

        print(
            f"{second[0]} ({second[4]} - {second[5]})"
        )


# Display employees with conflicts
print("\n" + "=" * 65)
print("               EMPLOYEES WITH SHIFT CONFLICTS")
print("=" * 65)

unique_conflict_names = []

for name in employees_with_conflicts:

    if name not in unique_conflict_names:
        unique_conflict_names.append(name)

if len(unique_conflict_names) == 0:

    print("All employee shifts are conflict-free.")

else:

    for name in unique_conflict_names:
        print(name)


# Final summary
print("\n" + "=" * 65)
print("                       FINAL SUMMARY")
print("=" * 65)

print("Total Employees       :", NUMBER_OF_EMPLOYEES)
print("Total Shift Conflicts :", len(conflicts))
print("Employees with Issues :", len(unique_conflict_names))
print(
    "Conflict-Free Employees:",
    NUMBER_OF_EMPLOYEES - len(unique_conflict_names)
)

print("\nEmployee shift analysis completed.")
