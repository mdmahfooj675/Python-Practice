# 1. Student Marks Manager
# Students ka naam aur marks dictionary mein store karo. Add, view, average marks, aur sabse zyada marks wale student ko dhoondhna.
# Naya concept: max() ke saath key argument, aur average ka calculation.

def add_student(students: dict[str, float], name: str, marks: float) -> None:
    name = name.strip()
    if not name:
        print("Name cannot be empty.")
        return
    students[name] = marks
    print(f"Saved: {name} -> {marks}")


def view_students(students: dict[str, float]) -> None:
    if not students:
        print("No student records found.")
        return
    print("\n--- Student Marks ---")
    for name, marks in students.items():
        print(f"{name}: {marks}")


def average_marks(students: dict[str, float]) -> float | None:
    if not students:
        return None
    return sum(students.values()) / len(students)


def top_student(students: dict[str, float]) -> tuple[str, float] | None:
    if not students:
        return None
    best_name = max(students, key=students.get)
    return best_name, students[best_name]


def main() -> None:
    students: dict[str, float] = {}

    while True:
        print("\n1. Add student")
        print("2. View students")
        print("3. Average marks")
        print("4. Top student")
        print("5. Exit")

        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            name = input("Student name: ")
            try:
                marks = float(input("Marks: "))
            except ValueError:
                print("Enter a valid number for marks.")
                continue
            add_student(students, name, marks)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            avg = average_marks(students)
            if avg is None:
                print("No student records to calculate average.")
            else:
                print(f"Average marks: {avg:.2f}")

        elif choice == "4":
            top = top_student(students)
            if top is None:
                print("No student records available.")
            else:
                name, marks = top
                print(f"Top student: {name} ({marks})")

        elif choice == "5":
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()