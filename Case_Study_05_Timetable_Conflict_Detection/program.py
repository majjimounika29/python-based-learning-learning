
# Case Study 05: Student Timetable Conflict Detection

print("=" * 60)
print("       STUDENT TIMETABLE CONFLICT DETECTION")
print("=" * 60)

NUMBER_OF_CLASSES = 5

timetable = []


# Convert HH:MM time into minutes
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


# Accept timetable details
for i in range(NUMBER_OF_CLASSES):

    print(f"\nEnter details for Class {i + 1}")

    day = input("Day: ").strip().capitalize()

    while day == "":
        print("Day cannot be empty.")
        day = input("Enter day again: ").strip().capitalize()

    subject = input("Subject: ").strip()

    while subject == "":
        print("Subject cannot be empty.")
        subject = input("Enter subject again: ").strip()

    # Validate start time
    while True:

        start_text = input("Start time (HH:MM): ")
        start = convert_to_minutes(start_text)

        if start is not None:
            break

        print("Invalid time. Use HH:MM format.")

    # Validate end time
    while True:

        end_text = input("End time (HH:MM): ")
        end = convert_to_minutes(end_text)

        if end is not None and end > start:
            break

        print("End time must be later than start time.")

    timetable.append([
        day, subject, start, end,
        start_text, end_text
    ])


# Compare classes to identify conflicts
conflicts = []
conflict_class_indices = []

for i in range(len(timetable)):

    for j in range(i + 1, len(timetable)):

        class_one = timetable[i]
        class_two = timetable[j]

        # Check whether classes are on the same day
        if class_one[0].lower() == class_two[0].lower():

            # Check for overlapping time periods
            if (class_one[2] < class_two[3] and
                
                    class_two[2] < class_one[3]):

                conflicts.append((class_one, class_two))

                conflict_class_indices.append(i)
                conflict_class_indices.append(j)


# Display timetable
print("\n" + "=" * 60)
print("                  WEEKLY TIMETABLE")
print("=" * 60)

for item in timetable:

    print(
        f"{item[0]:12} | {item[1]:15} | "
        f"{item[4]} - {item[5]}"
    )


# Display conflict report
print("\n" + "=" * 60)
print("                  CONFLICT REPORT")
print("=" * 60)

if len(conflicts) == 0:

    print("No timetable conflicts found.")

else:

    for number, conflict in enumerate(conflicts, start=1):

        first = conflict[0]
        second = conflict[1]

        print(f"\nConflict {number}:")
        print(f"Day: {first[0]}")
        print(
            f"{first[1]} ({first[4]} - {first[5]})"
        )
        print(
            f"{second[1]} ({second[4]} - {second[5]})"
        )


# Display conflict-free classes
print("\n" + "=" * 60)
print("             CONFLICT-FREE CLASSES")
print("=" * 60)

conflict_free_count = 0

for i in range(len(timetable)):

    if i not in conflict_class_indices:

        item = timetable[i]

        print(
            f"{item[0]} - {item[1]} "
            f"({item[4]} - {item[5]})"
        )

        conflict_free_count += 1

if conflict_free_count == 0:
    print("No conflict-free classes found.")

print("\nTotal Classes     :", NUMBER_OF_CLASSES)
print("Total Conflicts   :", len(conflicts))
print("Conflict-Free     :", conflict_free_count)

print("\nTimetable checking completed.")
