def main(
        name: str = "Mark Organiser",
        version: str = "1.0.0",
        description: str = "A simple mark organiser application",
):
    print(f"{name} v{version}")
    print(description)

    students = {}
    while True:
        student_name = input("Enter student name (or 'done' to finish): ").strip()
        if student_name.casefold() == "done":
            break
        if not student_name:
            print("Name cannot be empty.")
            continue

        key = student_name.casefold()
        if key in students:
            print("A student with that name is already saved.")
            continue

        students[key] = collect_student(student_name)

    if not students:
        print("No student profiles were entered.")
        return

    while True:
        search_name = input(
            "Enter a student name to display (or 'done' to exit): "
        ).strip()
        if search_name.casefold() == "done":
            break

        student = students.get(search_name.casefold())
        if student is None:
            print("Student not found.")
            continue

        display_student(student)


def collect_student(student_name):
    roll_number = input("Enter roll number: ").strip()
    class_name = input("Enter class: ").strip()
    marks = []

    while True:
        entered_mark = input(
            "Enter a mark out of 100 (or 'done' to finish): "
        ).strip()
        if entered_mark.casefold() == "done":
            if marks:
                break
            print("Enter at least one mark before typing 'done'.")
            continue

        try:
            mark = float(entered_mark)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if not 0 <= mark <= 100:
            print("Marks must be between 0 and 100.")
            continue
        marks.append(mark)

    average_marks = sum(marks) / len(marks)
    return {
        "name": student_name,
        "marks": marks,
        "roll_number": roll_number,
        "class": class_name,
        "percentage": average_marks,
        "average_marks": average_marks,
    }


def display_student(student):
    marks = ", ".join(f"{mark:g}" for mark in student["marks"])
    print(f"\nName: {student['name']}")
    print(f"Marks: {marks}")
    print(f"Roll number: {student['roll_number']}")
    print(f"Class: {student['class']}")
    print(f"Percentage: {student['percentage']:.2f}%")
    print(f"Average marks: {student['average_marks']:.2f}\n")


main()
