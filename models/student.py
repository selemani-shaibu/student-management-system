from models.classroom import ClassManagement

class Student:
    def __init__(self,
        admission_number: str,
        first_name: str,
        middle_name: str,
        last_name: str,
        gender: str,
        date_of_birth: str,
        class_id: str,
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
        self.class_id = class_id
        self.guardian_name = guardian_name
        self.guardian_phone = guardian_phone
        self.enrollment_year = enrollment_year
        self.status = status

    def display_student(self):
        print(f"""
NAME           :  {self.first_name} {self.middle_name} {self.last_name}
GENDER         :  {self.gender}
DATE OF BIRTH  :  {self.date_of_birth}
CLASS NAME     :  {self.class_id}
GUARDIAN NAME  :  {self.guardian_name}
GUARDIAN PHONE :  {self.guardian_phone}
ENROLLMENT YEAR:  {self.enrollment_year}
STATUS         :  {self.status}
""")

class StudentManagement:
    def __init__(self, class_management):
        self.all_students = []
        self.class_management = class_management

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

        target_class = None

        class_id = input("Enter class name: ")

        for classi in self.class_management.all_classes:
            if classi.class_id == class_id:
                target_class = classi
                break
        if target_class == None:
            return "\n❌ Class not found!"

        if len(target_class.students_enrolled) >= target_class.capacity:
            return "Can`t add another student, class is fully."
        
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
            class_id,
            guardian_name,
            guardian_phone,
            year_enrolled,
            status
        )    

        
        self.all_students.append(new_student)
        target_class.students_enrolled.append(admission_number)
        return "Student created successfully."

    def get_full_name(self):
        admission_number = input("Enter the admission number of the student: ")

        if not self.all_students:
            return "\n❌ No student registered."
        
        for student in self.all_students:
            if student.admission_number == admission_number:
                return f"NAME: {student.first_name.upper()} {student.middle_name.upper()} {student.last_name.upper()}"
        return "\n❌ student not found!"

            
    def get_full_details_of_student(self):
        if not self.all_students:
            return "\n❌ No student registered."

        admission_number = input("Enter the admission number of the student: ")
        
        for student in self.all_students:
            if student.admission_number == admission_number:
                student.display_student()
                return
        return "\n❌ Student not found!."



    def change_class(self):
        admission_number = input("Enter the admission number of the student: ")
        new_class = input("Enter new class for the student: ")

        for student in self.all_students:
            if student.admission_number == admission_number:
                student.class_id = new_class
                return "✅ student class changed successfully."
        return "\n❌ student not found! please try again."

    def delete_student(self):        
        admission_number = input("Enter the admission number of the student you want to delete: ")
        class_id = input("Enter class id to delete student: ")

        if not self.all_students:
            return "\n❌ No student registered!"


        for classi in self.class_management.all_classes:
            if classi.class_id == class_id:
                classi.remove(admission_number)

            else:
                return "Invalid class id."
        
        for student in self.all_students:
            if student.admission_number == admission_number:
                self.all_students.remove(student)
                return "✅ Student deleted successfully."
        return "\n❌ Student not found. please check admission number again."

    def display_all_student(self):
        if not self.all_students:
            return "No student registered."

        print("============== ALL STUDENTS =================")

        for student in self.all_students:
            print(
                f"{student.first_name} | {student.last_name} | {student.gender} | {student.class_id} | {student.enrollment_year} | {student.status}"
            )
