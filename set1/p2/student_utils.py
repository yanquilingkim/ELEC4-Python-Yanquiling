
# Custom module for student grade calculations

from math import fsum


# Calculate the average of all grades
def calculate_average(grades):
    return fsum(grades) / len(grades)


# Determine if the student passed or failed
def get_status(grades):
    average = calculate_average(grades)

    if average >= 75:
        return "PASSED"
    else:
        return "FAILED"


# Get the highest grade
def get_highest_grade(grades):
    return max(grades)


# Get the lowest grade
def get_lowest_grade(grades):
    return min(grades)
