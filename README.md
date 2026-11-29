## Set 1 - Python Programming Activities

Name: your name
Section: IV-BSIT B

## P1: Student Grade Calculator
**File:** `p1_grade_calculator.py`

A menu-driven program with three options: Enter Grades, View Results, and Exit. It keeps running until the user chooses Exit.

**How it works:**
1. The user chooses 1 and enters how many grades there will be, then types each grade.
2. Each grade is validated. If the input is not a number or is outside 0 to 100, the program shows an error message and asks again.
3. The grades are saved in a list.
4. The user chooses 2 to view the results. The program uses separate functions to compute the average, find the highest grade, find the lowest grade, and decide the status.
5. The status is PASSED if the average is 75 or higher, otherwise FAILED.

**Sample run:** grades 80, 90, 70, 85, 80 give an average of 81.00, highest 90.0, lowest 70.0, and status PASSED.

![P1 sample run](p1_sample_run.png)

## P2: Main Program
**File:** `p2_main.py`

A program that asks for grades and prints a grade report.

**How it works:**
1. The user enters how many grades there will be, then types each grade.
2. The program has four functions: `calculate_average`, `get_highest_grade`, `get_lowest_grade`, and `get_status`. It calls all four on the entered grades.
3. It uses the built-in `datetime` module (`import datetime`) to get the current date and time, and `from math import fsum` to add the grades.
4. The report shows the average, highest, lowest, status, and the date and time it was generated.

**Sample run:** grades 85, 90, 80, 75, 87 give an average of 83.4, highest 90.0, lowest 75.0, and status PASSED.

![P2 output](p2_output.png)

## P3: Student Record Manager
**File:** `p3_record_manager.py`

A menu-driven program that manages a collection of student names with five options: Add, Remove, Search, Display All, and Exit. Each operation is its own function.

**How it works:**
1. Names are stored in a list, which keeps the original spelling and is used for displaying.
2. A set of lowercase names is used to check for duplicates, so "Juan Cruz" and "juan cruz" are treated as the same name. A duplicate shows "Student already exists!" instead of being added.
3. Remove deletes a name (not case-sensitive) from both the list and the set.
4. Search works on a partial name, so typing "cruz" finds "Juan Cruz".
5. Display shows the names in alphabetical order, numbered, with the total count.

**Sample run:** adding Ryu Yan, Cha Ong, and Mark Sy, then trying Ryu Yan again, shows the duplicate message. Display lists the three names alphabetically with a total of 3. After Ryu Yan is removed, the total is 2.

![P3 sample run](p3_screenshot.png)

## P4: Safe Menu Program
**File:** `p4_exceptions.py`

A menu-driven program that does not crash on bad input. It has Divide Numbers, Open File, and Exit.

**How it works:**
1. **Divide Numbers** asks for two numbers inside a `try` block. A non-numeric input raises `ValueError` ("Invalid input!"), and dividing by zero raises `ZeroDivisionError` ("Cannot divide by zero!"). If there is no error, the `else` block prints the result.
2. **Open File** asks for a file name and reads it. A missing file raises `FileNotFoundError` ("File not found!"), and a folder name raises `IsADirectoryError`. If there is no error, the `else` block prints the file contents.
3. The `finally` block runs every time and prints a "finished" message.
4. Any menu choice other than 1, 2, or 3 shows "Invalid menu choice. Try again." and the menu appears again.

**Sample run:** `a` shows the invalid input message, 9 divided by 0 shows the division by zero message, `asan.txt` shows the file not found message, and menu choice 9 shows the invalid menu message.

![P4 errors](p4_errors.png)
