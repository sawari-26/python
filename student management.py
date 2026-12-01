class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("name:", self.name)
        print("roll number:", self.roll_no)
        print("marks:", self.marks)

class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self, name, roll_no, marks):
        # Use a different variable name ('new_student') so it doesn't clash with the class name
        new_student = Student(name, roll_no, marks)
        self.students.append(new_student)
        return True

    def display_students(self):
        for s in self.students:
            # Access object attributes with dot notation (s.name) instead of dictionary brackets
            print(f"Name: {s.name}, Roll No: {s.roll_no}, Marks: {s.marks}")

def main():
    system = StudentManagementSystem()
    system.add_student("sawari", 20, "80")
    system.display_students()


if __name__ == "__main__":
    main()