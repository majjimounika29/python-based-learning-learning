
# Case Study 09: Student Academic Risk Classification

print("===== STUDENT ACADEMIC RISK CLASSIFICATION =====")

students = []

number = 5
subjects = ["Python", "Mathematics", "Physics"]

# Collect student details
for i in range(number):
    print(f"\nEnter details for Student {i + 1}")

    name = input("Student name: ").strip()

    marks = []

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter {subject} marks (0-100): "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    while True:
        try:
            attendance = float(input("Enter attendance percentage: "))

            if 0 <= attendance <= 100:
                break
            else:
                print("Attendance must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

    # Store student details as a list
    students.append([name, marks, attendance])

# Analyze academic performance
print("\n========== ACADEMIC RISK REPORT ==========")

low_risk = 0
medium_risk = 0
high_risk = 0

for student in students:
    name, marks, attendance = student

    average = sum(marks) / len(marks)

    # Risk classification rules
    if average < 40 or attendance < 60:
        risk = "HIGH RISK"
        high_risk += 1

    elif average < 60 or attendance < 75:
        risk = "MEDIUM RISK"
        medium_risk += 1

    else:
        risk = "LOW RISK"
        low_risk += 1

    print(f"\nStudent Name : {name}")
    print(f"Average Marks: {average:.2f}")
    print(f"Attendance   : {attendance:.2f}%")
    print(f"Risk Level   : {risk}")

    if risk == "HIGH RISK":
        print("Suggestion   : Needs immediate academic support.")

    elif risk == "MEDIUM RISK":
        print("Suggestion   : Needs regular monitoring.")

    else:
        print("Suggestion   : Continue current study habits.")

# Final summary
print("\n========== FINAL SUMMARY ==========")
print(f"Low Risk Students   : {low_risk}")
print(f"Medium Risk Students: {medium_risk}")
print(f"High Risk Students  : {high_risk}")

print("\nAcademic risk analysis completed.")
