def add_student():

    while True:

        name = input("Enter student name (press Enter to stop): ")

        if name == "":
            break

        grade = input("Enter student grade: ")

        with open("students.txt", "a") as file:
            file.write(name + "," + grade + "\n")

        print("Student added successfully\n")


def view_students():

    try:
        with open("students.txt", "r") as file:
            students = file.readlines()

        if not students:
            print("No students found")
            return

        print("\nStudent List With Grades")
        print("------------------------")

        for s in students:
            name, grade = s.strip().split(",")
            print("Name:", name, "| Grade:", grade)

    except FileNotFoundError:
        print("Student file not found")


def delete_student():

    name = input("Enter student name to delete: ")

    with open("students.txt", "r") as file:
        students = file.readlines()

    with open("students.txt", "w") as file:
        for s in students:

            student_name, grade = s.strip().split(",")

            if student_name != name:
                file.write(s)

    print("Student and grade deleted if existed")


def search_student():

    name = input("Enter student name to display grade: ")

    found = False

    with open("students.txt", "r") as file:
        students = file.readlines()

    for s in students:

        student_name, grade = s.strip().split(",")

        if student_name == name:
            print("\nStudent Found")
            print("Name:", student_name)
            print("Grade:", grade)
            found = True

    if not found:
        print("Student not found")


while True:

    print("\n====== Student Management System ======")
    print("1. Add Student Grade")
    print("2. Display Students With Grades")
    print("3. Delete Student With Grade")
    print("4. Search Student Grade")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        search_student()

    elif choice == "5":
        print("Program closed")
        break

    else:
        print("Invalid option")