# P1: Student Grade Calculator

grades = []


# Function 1: Enter grades (with input validation)
def accept_grades():
    student_grades = []

    # Ask for how many grades (must be a whole number of at least 1)
    while True:
        try:
            number = int(input("How many grades will you enter? "))
            if number >= 1:
                break
            print("Please enter at least 1 grade.")
        except ValueError:
            print("Please enter a whole number.")

    # Ask for each grade (must be a number from 0 to 100)
    for i in range(number):
        while True:
            try:
                grade = float(input(f"Enter grade {i + 1}: "))

                if 0 <= grade <= 100:
                    student_grades.append(grade)
                    break
                else:
                    print("Grade must be from 0 to 100.")

            except ValueError:
                print("Please enter a valid number.")

    return student_grades


# Function 2: Calculate average
def calculate_average(grades):
    return sum(grades) / len(grades)


# Function 3: Get highest grade
def get_highest_grade(grades):
    return max(grades)


# Function 4: Get lowest grade
def get_lowest_grade(grades):
    return min(grades)


# Function 5: Check pass or fail (passing average is 75)
def get_status(grades):
    average = calculate_average(grades)

    if average >= 75:
        return "PASSED"
    else:
        return "FAILED"


# Main menu
while True:
    print("\n===== STUDENT GRADE CALCULATOR =====")
    print("1. Enter Grades")
    print("2. View Results")
    print("3. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        grades = accept_grades()
        print("Grades successfully entered!")

    elif choice == "2":
        if len(grades) == 0:
            print("Please enter grades first.")
        else:
            print("\n===== STUDENT RESULTS =====")
            print("Grades Entered:", grades)
            print(f"Average Grade: {calculate_average(grades):.2f}")
            print("Highest Grade:", get_highest_grade(grades))
            print("Lowest Grade:", get_lowest_grade(grades))
            print("Status:", get_status(grades))

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")


# Local and Global Variables:
# A global variable is created outside any function, so it can be used anywhere in the file, while a local variable is created inside a function and exists only while that function runs.
# In my program, grades at the top of the file is global because the main menu keeps it between choices, so the results can be viewed after the grades are entered.
# The variables student_grades, number, grade, and average are local because they exist only inside accept_grades() and get_status().
# The parameter named grades in calculate_average() is also local, even though it has the same name as the global one, because it only holds the list passed into the function.
# Because of this, my computing functions do not depend on the global variable and can be reused with any list of grades.