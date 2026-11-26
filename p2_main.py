# P2: Main Program

import datetime            # import style 1: import module
from math import fsum      # import style 2: from module import name


# Get the average (fsum is from the built-in math module)
def calculate_average(grades):
    return fsum(grades) / len(grades)


# Get the highest grade
def get_highest_grade(grades):
    return max(grades)


# Get the lowest grade
def get_lowest_grade(grades):
    return min(grades)


# Check if passed or failed
def get_status(grades):
    if calculate_average(grades) >= 75:
        return "PASSED"
    else:
        return "FAILED"


# Enter the grades
grades = []
number = int(input("How many grades will you enter? "))

for i in range(number):
    grade = float(input("Enter grade: "))
    grades.append(grade)

# Current date and time (datetime is a built-in module)
now = datetime.datetime.now()

# Show the report
print("\n===== STUDENT GRADE REPORT =====")
print("Average:", round(calculate_average(grades), 2))
print("Highest:", get_highest_grade(grades))
print("Lowest:", get_lowest_grade(grades))
print("Status:", get_status(grades))
print("Report generated on:", now.strftime("%B %d, %Y - %I:%M %p"))