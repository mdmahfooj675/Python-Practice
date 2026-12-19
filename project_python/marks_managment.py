Student_marks = {}

while True:
    print("\n ===== Student Marks Manager =====")
    print("1. Add Student & Marks")
    print("2. View Student & Marks")
    print("3. Average Marks")
    print("4. Topper Student & Marks")
    print("5. Exit")

    choice = input("Enter Choice : ")

    # Add student and thier marks
    if choice == "1":
        name = input("Enter the student name : ")
        marks = float(input("Enter the student marks : "))

        Student_marks[name] = marks
        print("Student added successfully...")


    # View student and marks
    elif choice == "2":
        if not Student_marks:
            print("No records found.")
        else:
            for name, marks in Student_marks.items():
                print(f"{name}: {marks}")


    # average student and marks
    elif choice == "3":
        if not Student_marks:
            print("No records found.")
        else:
            avg = sum(Student_marks.values()) / len(Student_marks)
            print(f"Average Marks: {avg:.2f}")


    # Topper student and marks
    elif choice == "4":
        if not Student_marks:
            print("No records found.")
        else:
            topper = max(Student_marks, key=Student_marks.get)
            print(f"Topper: {topper} ({Student_marks[topper]})")

    # exit
    elif choice == "5":
        print("Thank you for using student marks management system")
        break