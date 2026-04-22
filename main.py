# main.py

from manageentireStudent import Models
from student import StudentClass

def mainScreen():
    model = Models()  

    while True:
        print("\n--- Student Score Tracker ---")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Save to file")
        print("5. Load from file")
        print("6. Exit")
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            cName = input("Enter Student's Name: ")
            marks = {}
            while True:
                cSubject = input("Enter subject name (or type 'done' to finish): ")
                if cSubject.lower() == 'done':
                    break
                cMarks = int(input(f"Enter marks for {cSubject}: "))
                marks[cSubject] = cMarks
            objName = StudentClass()
            objName.inputValues(cName, **marks)
            model.add_student(objName)

        elif choice == 2:
            all_students = model.show_all_students()
            for student in all_students:
                print(student)
                print(f"Average: {student.avg():.2f}")
                print(f"Percentage: {student.calculate_percentage():.2f}%\n")

        elif choice == 3:
            search_name = input("Enter student name to search: ")
            student = model.show_student_details(search_name)
            if student:
                print(student)
                print(f"Average: {student.avg():.2f}")
                print(f"Percentage: {student.calculate_percentage():.2f}%")
            else:
                print("Student not found.")

        elif choice == 4:
            model.save_student_details()

        elif choice == 5:
            model.load_student_details()

        elif choice == 6:
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    mainScreen()
