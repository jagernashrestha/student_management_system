import json
from student import StudentClass

class Models:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def show_all_students(self):
        return self.students

    def show_student_details(self, name):
        for student in self.students:
            if student.Name == name:
                return student
        return None

    def save_student_details(self, filename="students_data.json"):
        data = []
        for student in self.students:
            data.append({
                "Name": student.Name,
                "Marks": student.studentsmarks
            })
        with open(filename, 'w') as f:
            json.dump(data, f)
        print("Students data saved successfully.")

    def load_student_details(self, filename="students_data.json"):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                for entry in data:
                    student = StudentClass()
                    student.inputValues(entry['Name'], **entry['Marks'])
                    self.add_student(student)
            print("Students data loaded successfully.")
        except FileNotFoundError:
            print(" File not found. Starting fresh.")
