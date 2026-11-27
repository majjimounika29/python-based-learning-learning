
# Case Study 03: Examination Result and Grace-Mark Validation

print("=" * 55)
print("       EXAMINATION RESULT VALIDATION SYSTEM")
print("=" * 55)

# Subject details
subjects = ["Python", "Mathematics", "Physics", "Chemistry", "English"]

marks_list = []
final_marks = []

PASS_MARKS = 35
MAX_MARKS = 100
GRACE_LIMIT = 5

# Step 1: Accept marks from the user
print("\nEnter marks for the following subjects (0-100):")

for subject in subjects:

    while True:

        marks_input = input("Enter " + subject + " marks: ")

        if marks_input.isdigit():

            marks = int(marks_input)

            if 0 <= marks <= MAX_MARKS:
                marks_list.append(marks)
                break

            else:
                print("Invalid marks! Enter marks between 0 and 100.")

        else:
            print("Invalid input! Enter a whole number.")

# Step 2: Identify failed subjects
failed_subjects = []

for i in range(len(subjects)):

    if marks_list[i] < PASS_MARKS:
        failed_subjects.append(i)

# Step 3: Apply grace marks
grace_applied = False
grace_subject = ""

if len(failed_subjects) == 1:

    index = failed_subjects[0]
    shortage = PASS_MARKS - marks_list[index]

    if shortage <= GRACE_LIMIT:

        marks_list[index] += shortage
        grace_applied = True
        grace_subject = subjects[index]

# Step 4: Validate final marks
for marks in marks_list:

    if marks > MAX_MARKS:
        marks = MAX_MARKS

    final_marks.append(marks)

# Step 5: Display subject-wise results
print("\n" + "=" * 55)
print("                 FINAL RESULT")
print("=" * 55)

total_marks = 0
failed_count = 0

for i in range(len(subjects)):

    total_marks += final_marks[i]

    if final_marks[i] >= PASS_MARKS:
        result = "PASS"
    else:
        result = "FAIL"
        failed_count += 1

    print(
        subjects[i],
        ":",
        final_marks[i],
        "/ 100",
        "-",
        result
    )

# Step 6: Display grace-mark information
print("\n" + "-" * 55)
print("              GRACE MARK DETAILS")
print("-" * 55)

if grace_applied:

    print("Grace marks applied successfully.")
    print("Subject:", grace_subject)
    print("Grace marks awarded:", shortage)

else:
    print("No grace marks applied.")

# Step 7: Calculate aggregate percentage
percentage = (total_marks / 500) * 100

# Step 8: Determine final classification
print("\n" + "=" * 55)
print("              RESULT SUMMARY")
print("=" * 55)

print("Total Marks:", total_marks, "/ 500")
print("Percentage:", round(percentage, 2), "%")

if failed_count > 0:

    classification = "FAIL"
    print("Final Result: FAIL")

else:

    print("Final Result: PASS")

    if percentage >= 75:
        classification = "DISTINCTION"

    elif percentage >= 60:
        classification = "FIRST CLASS"

    elif percentage >= 50:
        classification = "SECOND CLASS"

    else:
        classification = "PASS"

print("Classification:", classification)

print("\nExamination Result Analysis Completed!")
print("=" * 55)
