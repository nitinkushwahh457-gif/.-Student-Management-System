
students = []

while True:
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Student Name: ")
        roll = input("Roll Number: ")

        students.append({
            "name": name,
            "roll": roll
        })

        print("Student Added Successfully!")

    elif choice == "2":
        for student in students:
            print(student["name"], student["roll"])

    elif choice == "3":
        roll = input("Enter Roll Number: ")

        for student in students:
            if student["roll"] == roll:
                print("Student Found:", student["name"])
                break
        else:
            print("Student Not Found!")

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
