
# P2: Custom Module - Student Grade Report

# Import the custom module
import student_utils

# Import specific functions from the custom module
from student_utils import get_highest_grade, get_lowest_grade, get_status

# Import built-in module for date and time
import datetime


# List to store student grades
grades = []

# Ask the user how many grades to enter
number = int(input("How many grades will you enter? "))

# Get grades from the user
for i in range(number):
    grade = float(input("Enter grade: "))
    grades.append(grade)


# Get the current date and time
now = datetime.datetime.now()


# Display the student grade report
print("\n===== STUDENT GRADE REPORT =====")
print("Average:", round(student_utils.calculate_average(grades), 2))
print("Highest:", get_highest_grade(grades))
print("Lowest:", get_lowest_grade(grades))
print("Status:", get_status(grades))
print("Report generated on:", now.strftime("%B %d, %Y - %I:%M %p"))
