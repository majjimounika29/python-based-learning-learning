
# Case Study 01: Advanced Numeric Pattern Generator

print("==========================================")
print("      ADVANCED NUMERIC PATTERN GENERATOR")
print("==========================================")

print("\n1. Hollow Diamond Pattern")
print("2. Symmetric Number Diamond")

choice = input("\nEnter your choice (1 or 2): ")

if choice == "1" or choice == "2":

    rows_input = input("Enter the number of rows (2 to 10): ")

    if rows_input.isdigit():

        rows = int(rows_input)

        if 2 <= rows <= 10:

            print("\nGenerated Pattern:\n")

            # Upper half of the diamond
            for i in range(1, rows + 1):

                spaces = rows - i

                if choice == "1":

                    if i == 1:
                        print(" " * spaces + "*")
                    else:
                        print(" " * spaces + "*" +
                              " " * (2 * i - 3) + "*")

                else:

                    numbers = ""

                    for j in range(1, i + 1):
                        numbers += str(j)

                    for j in range(i - 1, 0, -1):
                        numbers += str(j)

                    print(" " * spaces + numbers)

            # Lower half of the diamond
            for i in range(rows - 1, 0, -1):

                spaces = rows - i

                if choice == "1":

                    if i == 1:
                        print(" " * spaces + "*")
                    else:
                        print(" " * spaces + "*" +
                              " " * (2 * i - 3) + "*")

                else:

                    numbers = ""

                    for j in range(1, i + 1):
                        numbers += str(j)

                    for j in range(i - 1, 0, -1):
                        numbers += str(j)

                    print(" " * spaces + numbers)

            print("\nPattern generated successfully!")

        else:
            print("\nInvalid input!")
            print("Please enter rows between 2 and 10.")

    else:
        print("\nInvalid input!")
        print("Please enter a valid whole number.")

else:
    print("\nInvalid choice!")
    print("Please select either 1 or 2.")
