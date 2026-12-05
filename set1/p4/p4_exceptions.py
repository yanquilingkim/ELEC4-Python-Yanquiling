# P4: Safe Menu Program


# Division option
def divide_numbers():
    print("\n===== DIVISION =====")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 / num2

    except ValueError:
        print("Invalid input! Please enter numbers only.")

    except ZeroDivisionError:
        print("Cannot divide by zero!")

    else:
        print("Result:", result)

    finally:
        print("Division finished.")


# Open file option
def open_file():
    print("\n===== OPEN FILE =====")

    filename = input("Enter file name: ")

    try:
        file = open(filename, "r")
        content = file.read()
        file.close()

    except FileNotFoundError:
        print("File not found!")

    except IsADirectoryError:
        print("That is a folder, not a file!")

    else:
        print("\n===== FILE CONTENTS =====")
        print(content)

    finally:
        print("Open file finished.")


# Main menu
while True:
    print("\n===== SAFE MENU PROGRAM =====")
    print("1. Divide Numbers")
    print("2. Open File")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        divide_numbers()
    elif choice == "2":
        open_file()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid menu choice. Try again.")