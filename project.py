class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Roll No: {self.roll_no}")
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")
        print("------------------------")


class StudentManagement:
    def __init__(self):
        self.students = []   # List to store student objects

    def add_student(self, roll_no, name, marks):
        # Create student object and add to list
        student = Student(roll_no, name, marks)
        self.students.append(student)
        print("Student added successfully!\n")

    def view_students(self):
        if not self.students:
            print("No students found!\n")
        else:
            print("\n--- Student List ---")
            for student in self.students:
                student.display()

    def search_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                print("\n--- Student Found ---")
                student.display()
                return
        print("Student not found!\n")

    def delete_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                print("Student deleted successfully!\n")
                return
        print("Student not found!\n")


# -------- Main Program --------
system = StudentManagement()

while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        roll = input("Enter Roll No: ")
        name = input("Enter Name: ")
        marks = input("Enter Marks: ")
        system.add_student(roll, name, marks)

    elif choice == '2':
        system.view_students()

    elif choice == '3':
        roll = input("Enter Roll No to search: ")
        system.search_student(roll)

    elif choice == '4':
        roll = input("Enter Roll No to delete: ")
        system.delete_student(roll)

    elif choice == '5':
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.\n")