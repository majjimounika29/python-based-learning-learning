
# Case Study 06: Student Marks Matrix Analysis

print("=" * 65)
print("             STUDENT MARKS MATRIX ANALYSIS")
print("=" * 65)

# Project settings
NUMBER_OF_STUDENTS = 5
subjects = ["Python", "Mathematics", "Physics", "Chemistry"]

# Store student names and marks
student_names = []
marks_matrix = []

# Accept student details
for i in range(NUMBER_OF_STUDENTS):

    print(f"\nEnter details for Student {i + 1}")

    name = input("Student name: ").strip()

    while name == "":
        print("Name cannot be empty.")
        name = input("Enter student name again: ").strip()

    student_names.append(name)

    student_marks = []

    # Accept marks for each subject
    for subject in subjects:

        while True:

            mark_input = input(f"{subject} marks (0-100): ")

            if mark_input.isdigit():

                mark = int(mark_input)

                if 0 <= mark <= 100:
                    student_marks.append(mark)
                    break

            print("Invalid marks. Enter a whole number from 0 to 100.")

    marks_matrix.append(student_marks)


# Calculate student totals and averages
student_totals = []
student_averages = []

for marks in marks_matrix:

    total = sum(marks)
    average = total / len(subjects)

    student_totals.append(total)
    student_averages.append(average)


# Display marks matrix
print("\n" + "=" * 65)
print("                    STUDENT MARKS MATRIX")
print("=" * 65)

print(f"{'Student':15}", end="")

for subject in subjects:
    print(f"{subject:15}", end="")

print(f"{'Total':10}{'Average':10}")

for i in range(NUMBER_OF_STUDENTS):

    print(f"{student_names[i]:15}", end="")

    for mark in marks_matrix[i]:
        print(f"{mark:<15}", end="")

    print(f"{student_totals[i]:<10}{student_averages[i]:.2f}")


# Subject-wise analysis
print("\n" + "=" * 65)
print("                    SUBJECT-WISE ANALYSIS")
print("=" * 65)

for j in range(len(subjects)):

    subject_marks = []

    for i in range(NUMBER_OF_STUDENTS):
        subject_marks.append(marks_matrix[i][j])

    highest = max(subject_marks)
    lowest = min(subject_marks)
    average = sum(subject_marks) / NUMBER_OF_STUDENTS

    print(f"\nSubject: {subjects[j]}")
    print("Highest Marks :", highest)
    print("Lowest Marks  :", lowest)
    print("Average Marks :", round(average, 2))


# Identify class topper
highest_total = max(student_totals)

print("\n" + "=" * 65)
print("                     CLASS TOPPER")
print("=" * 65)

for i in range(NUMBER_OF_STUDENTS):

    if student_totals[i] == highest_total:

        print("Student Name :", student_names[i])
        print("Total Marks  :", student_totals[i])
        print("Average      :", round(student_averages[i], 2))

print("\nMarks matrix analysis completed.")
