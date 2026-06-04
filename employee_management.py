while True:

    print("\nEmployee Management System")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        print("Add Employee")

    elif choice == "2":
        print("View Employees")

    elif choice == "3":
        break

    else:
        print("Invalid Choice")