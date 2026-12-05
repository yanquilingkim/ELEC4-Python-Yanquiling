# ELEC 4 - Python Programming

**Name:** Kimber Yanquiling
**Section:** IV-BSIT B
**Course:** ELEC 4 - Python Programming

This repository contains my Python activities for Set 1 (P1 to P4) and Set 2 (P5 to P8).

## Activities

| Activity | Description | Folder |
|----------|-------------|--------|
| P1 | Student Grade Calculator: menu program that enters grades, computes the average, highest, lowest, and PASSED/FAILED status | [set1/p1](set1/p1/) |
| P2 | Main Program: grade report using functions, the `datetime` module, and `student_utils.py` | [set1/p2](set1/p2/) |
| P3 | Student Record Manager: add, remove, search, and display names using a list and a set | [set1/p3](set1/p3/) |
| P4 | Safe Menu Program: division and file opening with exception handling | [set1/p4](set1/p4/) |
| P5 | Student Information File System: saves student records in `students.txt` (add, display, search, update) | [set2/p5](set2/p5/) |
| P6 | Recursion Toolkit: factorial, Fibonacci, sum of numbers, and recursive search | [set2/p6](set2/p6/) |
| P7 | Student Management System with Classes: Student, Subject, and Section classes with a private grade | [set2/p7](set2/p7/) |
| P8 | Inheritance and Polymorphism: Person parent class with Student and Teacher child classes | [set2/p8](set2/p8/) |

## How to run

Open a terminal in the root folder of this repository, then run the command for each activity.

```
python set1/p1/p1_grade_calculator.py
python set1/p2/p2_main.py
python set1/p3/p3_record_manager.py
python set1/p4/p4_exceptions.py
python set2/p6/p6_recursion.py
python set2/p7/p7_classes.py
python set2/p8/p8_inheritance.py
```

P5 reads and writes `students.txt` in the folder where it is run, so run it from inside its own folder:

```
cd set2/p5
python p5_file_system.py
```

On Windows, `py` can be used instead of `python`.

---

# Set 1

## P1: Student Grade Calculator

**File:** `set1/p1/p1_grade_calculator.py`

A menu-driven program with three options: Enter Grades, View Results, and Exit. Each grade is validated (a number from 0 to 100). The results show the average, highest, lowest, and a PASSED or FAILED status (passing average is 75).

![P1 sample run](set1/p1/screenshots/p1_sample_run.png)

## P2: Main Program

**File:** `set1/p2/p2_main.py` (uses `set1/p2/student_utils.py`)

Asks for grades and prints a grade report. It uses the built-in `datetime` module for the date and time, and imports its helper functions from `student_utils.py`.

![P2 output](set1/p2/screenshots/p2_output.png)

## P3: Student Record Manager

**File:** `set1/p3/p3_record_manager.py`

A menu-driven program with Add, Remove, Search, Display All, and Exit. A list keeps the names in order, and a set of lowercase names stops duplicates. Search works on partial names, and the display is alphabetical.

![P3 sample run](set1/p3/screenshots/p3_screenshot.png)

## P4: Safe Menu Program

**File:** `set1/p4/p4_exceptions.py`

A menu-driven program that does not crash on bad input. It handles `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, and `IsADirectoryError`, and uses `try`, `except`, `else`, and `finally`.

![P4 errors](set1/p4/screenshots/p4_errors.png)

---

# Set 2

## P5: Student Information File System

**File:** `set2/p5/p5_file_system.py`
**Data file:** `set2/p5/students.txt`

Keeps student records (ID, full name, course/section, general average) in a text file, one student per line. When the program starts it loads the existing records, and it continues with an empty list if the file does not exist. The menu can add, display all, search by ID, and update a student, and changes are saved to the file. Invalid input (such as letters in the average) is handled with `try` and `except`. All file operations use `with open(...)`.

![P5 records after reopening](set2/p5/screenshots/P5_Records_After_Reopening.png)

![P5 search and update](set2/p5/screenshots/P5_Records_Search_Update.png)

## P6: Recursion Toolkit

**File:** `set2/p6/p6_recursion.py`

Four recursive functions with no loops inside them: `factorial(n)`, `fibonacci(n)` (also displays the first n terms), `sum_numbers(n)`, and `search(items, target)`. A comment above each function names its base case and its recursive call. The user chooses which function to run from a menu.

![P6 recursion toolkit](set2/p6/screenshots/P6_Recursion_Toolkit.png)

## P7: Student Management System with Classes

**File:** `set2/p7/p7_classes.py`

Models a simple school with three classes: `Student`, `Subject`, and `Section`. The Student class sets its attributes through `__init__`, has methods to display and update information, and keeps the grade in a private attribute (`__grade`) with a getter and a setter that rejects invalid values. A Section object holds several Student objects and Subject objects and can list them.

![P7 output](set2/p7/screenshots/P7_Student_Management_System.png)

## P8: Inheritance and Polymorphism

**File:** `set2/p8/p8_inheritance.py`

A parent class `Person` with the child classes `Student` and `Teacher`. Each child calls `super().__init__()`, adds its own attributes, and overrides `introduce()`. Objects of the different classes are placed in one list and `introduce()` is called on each to show polymorphism.

![P8 output](set2/p8/screenshots/P8_Inheritance_and_Polymorphism.png)