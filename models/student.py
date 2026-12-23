class Student:
    def __init__(self,
        admission_number: str,
        first_name: str,
        middle_name: str,
        last_name: str,
        gender: str,
        date_of_birth: str,
        class_name: str,
        guardian_name: str,
        guardian_phone: str,
        enrollment_year: int,
        status: str
    ):
        self.admission_number = admission_number
        self.first_name = first_name
        self.last_name = last_name
        self.middle_name = middle_name
        self.gender = gender
        self.date_of_birth = date_of_birth
        self.class_name = class_name
        self.guardian_name = guardian_name
        self.guardian_phone = guardian_phone
        self.enrollment_year = enrollment_year
        self.status = status

    def display_student(self):
        print(f"""
NAME           :  {self.first_name} {self.middle_name} {self.last_name}
GENDER         :  {self.gender}
DATE OF BIRTH  :  {self.date_of_birth}
CLASS NAME     :  {self.class_name}
GUARDIAN NAME  :  {self.guardian_name}
GUARDIAN PHONE :  {self.guardian_phone}
ENROLLMENT YEAR:  {self.enrollment_year}
STATUS         :  {self.status}
""")

class StudentManagement:
    def __init__(self):
        self.all_students = []

    def add_student(self):
        admission_number = input("Enter the admission number for the student: ")
        for student in self.all_students:
            if student.admission_number == admission_number:
                return "Admission number already exist!"
            
        first_name = input("Enter first name of student: ")
        middle_name  = input("Enter the middle name of the student: ")
        last_name = input("Enter the last name of student: ")
        gender = input("Enter the gender of the student: ")
        date_of_birth = input("Enter date of birth: ")
        class_name = input("Enter class name: ")
        guardian_name = input("Enter the guardian name: ")
        guardian_phone = input("Enter phone number of guardian: ")
        while True:
            try:
                year_enrolled = int(input("Enter year of enrollment: "))
                if year_enrolled <= 0:
                    print("year cannot less than zero.")
                    continue
                break
            except ValueError:
                print("Invalid value for the year.")

        status = input("Enter the status of student(Active, Not active)")

        new_student = Student(
            admission_number,
            first_name,
            middle_name,
            last_name,
            gender,
            date_of_birth,
            class_name,
            guardian_name,
            guardian_phone,
            year_enrolled,
            status
        )    

        self.all_students.append(new_student)
        return "Student created successfully."

    def get_full_name(self, admission_number):
        if not self.all_students:
            return "No student registered."
        
        for student in self.all_students:
            if student.admission_number == admission_number:
                return f"NAME: {student.first_name.upper()} {student.middle_name.upper()} {student.last_name.upper()}"
        return "student not found!"

            
    def get_full_details_of_student(self, admission_number):
        if not self.all_students:
            return "No student registered."

        for student in self.all_students:
            if student.admission_number == admission_number:
                student.display_student()
                return
        print("Student not found!.")



    def change_class(self, admission_number, class_name):
        for student in self.all_students:
            if student.admission_number == admission_number:
                student.class_name = class_name
                return "✅ student class changed successfully."
                return
        return "❌ student not found!"

    def delete_student(self, admission_number):
        for student in self.all_students:
            if student.admission_number == admission_number:
                self.all_students.remove(student)
                return "✅ Student deleted successfully."
        return "Student not found."

    def display_all_student(self):
        if not self.all_students:
            print("No student registered.")
            return

        print("============== ALL STUDENTS =================")

        for student in self.all_students:
            print(
                f"{student.first_name} | {student.last_name} | {student.gender} | {student.class_name} | {student.enrollment_year} | {student.status}"
            )
