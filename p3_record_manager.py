# P3: Student Record Manager

students = []          # list of names
student_names = set()  # set of lowercase names (to stop duplicates)


# Add a student
def add_student():
    name = input("Enter student name: ").strip()

    if name == "":
        print("Name cannot be empty.")
    elif name.lower() in student_names:
        print("Student already exists!")
    else:
        students.append(name)
        student_names.add(name.lower())
        print("Student added!")


# Remove a student
def remove_student():
    name = input("Enter student name to remove: ").strip()

    for student in students:
        if student.lower() == name.lower():
            students.remove(student)
            student_names.remove(student.lower())
            print("Student removed!")
            return

    print("Student not found.")


# Search a student (partial name works)
def search_student():
    name = input("Enter name to search: ").strip().lower()
    found = False

    for student in students:
        if name in student.lower():
            print("Found:", student)
            found = True

    if found == False:
        print("Student not found.")


# Display all students
def display_students():
    print("\n===== STUDENT LIST =====")

    if len(students) == 0:
        print("No students yet.")
    else:
        sorted_students = sorted(students, key=str.lower)
        number = 1

        for student in sorted_students:
            print(str(number) + ". " + student)
            number = number + 1

        print("Total students:", len(students))


# Main menu
while True:
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Search Student")
    print("4. Display All Students")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        remove_student()
    elif choice == "3":
        search_student()
    elif choice == "4":
        display_students()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")


# Difference Between a List and a Set:
# A list keeps items in order and allows duplicates, while a set only keeps unique items.
# In my program, I used a list called students to store the names and to show them in alphabetical order.
# I used a set called student_names to store the lowercase names and check if a name already exists.
# Because of the set, Juan Cruz and juan cruz are treated as the same name.