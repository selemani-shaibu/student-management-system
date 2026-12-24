class ClassRoom:
    def __init__(
            self,
            class_id,
            class_name,
            class_teacher,
            capacity,
            academic_year
            ):
        
        self.class_id = class_id
        self.class_name = class_name
        self.class_teacher = class_teacher
        self.capacity = capacity
        self.academic_year = academic_year
        self.students_enrolled = []


class ClassManagement:
    def __init__(self):
        self.all_classes = []

    def add_classroom(self):
        class_id = input("Enter id for the new class: ")

        for classi in self.all_classes:
            if classi.class_id == class_id:
                return "ID provided already exist!"
            
        class_name = input("Enter the name of the class: ")
        class_teacher = input("Enter name of the class teacher: ")

        while True:
            try:
                capacity = int(input("Enter the capacity of the class: "))
                if capacity <= 0:
                    print("capacity cannot be less or equal to 0")
                    continue
                break
            except ValueError:
                print("Invalid input! Enter integer value for the capacity.")

        while True:
            try:
                academic_year = int(input("Enter academic year: "))
                if academic_year <= 0:
                    continue
                break
            except ValueError:
                print("Academic year cannot be less than 0.")

        new_class = ClassRoom(class_id, class_name, class_teacher, capacity, academic_year)

        self.all_classes.append(new_class)
        return "✅ class created successfully."

        
            

    def transfer_student(self):
        admission_number = input("Enter the admission number of the student: ")
        id_previous_class = input("Enter id of the old class: ")
        id_new_class = input("Enter the id of new class: ")

        for classi in self.all_classes:
            if classi.class_id == id_previous_class:
                classi.students_enrolled.remove(admission_number)
            
        for classi in self.all_classes:
            if classi.admission_number == id_new_class:
                classi.students.enrolled.append(admission_number)
                return "✅ student transfered successfully."


    def show_student_registered_inclass(self, student_management):
        class_id = input("Enter the id of the class: ")

        for classi in self.all_classes:
            if classi.class_id == class_id:
                print(f"\nCLASS NAME: {classi.class_name}")
                print(f"CLASS ID  : {classi.class_id}")
                print(f"CLASS TEACHER: {classi.class_teacher}")
                print("\n ======= REGISTERED STUDENTS ======")

                if not classi.students_enrolled:
                    print("\n❌ No student enrolled in this class.")
                    return 

                for admission_number in classi.students_enrolled:
                    for student in student_management.all_students:
                        if student.admission_number == admission_number:
                            print(
                                f"{student.admission_number} | "
                                f"{student.first_name} | "
                                f"{student.middle_name} | "
                                f"{student.last_name}"
                                )
                            break
                return 
            
            print("\n❌ Class not found!")
    
    
            




