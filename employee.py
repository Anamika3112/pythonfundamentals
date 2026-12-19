employees = {}

while True:
    print("\nEmployee Management System")
    print("1. Add Employee")
    print("2. Delete Employee")
    print("3. Search Employee")
    print("4. View Employees")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        emp_id = input("Enter employee ID: ")

        if emp_id in employees:
            print("Employee already exists!")
        else:
            name = input("Enter employee name: ")
            salary = float(input("Enter salary: "))

            employees[emp_id] = [name, salary]
            print("Employee added successfully!")

    elif choice == "2":
        emp_id = input("Enter employee ID: ")

        if emp_id in employees:
            del employees[emp_id]
            print("Employee deleted successfully!")
        else:
            print("Employee not found!")

    elif choice == "3":
        emp_id = input("Enter employee ID: ")

        if emp_id in employees:
            print("Name:", employees[emp_id][0])
            print("Salary:", employees[emp_id][1])
        else:
            print("Employee not found!")

    elif choice == "4":
        if not employees:
            print("No employees found!")
        else:
            for emp_id in employees:
                print("ID:", emp_id)
                print("Name:", employees[emp_id][0])
                print("Salary:", employees[emp_id][1])
                print("------------------")

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")