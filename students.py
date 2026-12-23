#student management system
class Student:
    def __init__(self, roll_no, name, course, marks):
        self.roll_no = roll_no
        self.name = name
        self.course = course
        self.marks = marks
    def display(self):
        print(f"{self.roll_no}\t{self.name}\t{self.course}\t{self.marks}")

class StudentManagementSystem:
    def __init__(self):
        self.students = []
    
    def add_student(self):
        roll_no = int(input("Enter a roll number: "))
        name = input("Enter student name: ")
        course = input("Enter student course: ")
        marks = float(input("Enter student marks: "))
        
        student = Student(roll_no, name, course, marks)
        
        self.students.append(student)
        print("✅ student added successfully.")
    
    def display_students(self):
        if not self.students:
            print("No student records found!")
            return 
        print("Roll No\tName\tcourse\tMarks")
        print("==================================================")
        for student in self.students:
            student.display()
    
    def search_student(self):
        roll_num = int(input("Enter a roll No to search student: "))
        for student in self.students:
            if student.roll_no == roll_num:
                print("✅ student found!")
                student.display()
                return 
        print("❌ student not found!")
        
    def update_student(self):
        roll_no = int(input("Enter a roll number of the student: "))
        for student in self.students:
            if student.roll_no == roll_no:
                self.name = input("Enter a new name of the student: ")
                self.course = input("Enter a new course for the student: ")
                self.marks = float(input("Enter a new marks for the student: "))
                print("✅ student updated successfully.")
                return 
        print("❌ student not found!")                
    
    def delete_student(self):
        roll_no = int(input("Enter roll No to delete student: "))
        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                print("✅ student deleted successfully.")
                return
        print("❌ student not found!")
        return 

sms = StudentManagementSystem()
while True:
    print("\n============ student management system ============")
    print("1. Add student.")
    print("2. display students.")
    print("3. search student.")
    print("4. update student.")
    print("5. delete student.")
    print("6. exit student management system")
    
    choice = int(input("Enter your choice: "))
    if choice == 1:
        sms.add_student()
    elif choice == 2:
        sms.display_students()
    elif choice == 3:
        sms.search_student()
    elif choice == 4:
        sms.update_student()
    elif choice == 5:
        sms.delete_student()
    elif choice == 6:
        print("Thank you, student😊")
        break
    else:
        print("❌ Invalid input for choice! ")
        
            
    