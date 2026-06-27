student = {}

while True:
    print("\n----- STUDENT MANAGER -----")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":
        name = input("Enter student name: ")
        marks = int(input("Enter student marks: "))
        student[name] = marks
        print("Student added successfully!")

    # View All Students
    elif choice == "2":
        if len(student) == 0:
            print("No students found.")
        else:
            print("\nStudent List")
            for name in student:
                print(name, ":", student[name])

    # Check Result
    elif choice == "3":
        name = input("Enter student name: ")

        if name in student:
            if student[name] >= 40:
                print(name, "- PASS")
            else:
                print(name, "- FAIL")
        else:
            print("Student not found.")

    # Exit
    elif choice == "4":
        print("Thank you!")
        break

    # Invalid Choice
    else:
        print("Invalid choice! Please try again.")