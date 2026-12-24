from models.student import StudentManagement
from models.classroom import ClassManagement

class_management = ClassManagement()
school = StudentManagement(class_management)


while True:
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. STUDENT MANAGEMENT.")
    print("2. CLASS MANAGEMENT.")
    print("0. EXIT STUDENT MANAGEMENT SYSTEM.")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Enter the valid number for your choice.")
        continue


    if choice == 1:
        while True:
            print("\n========= STUDENT MANAGEMENT =======")
            print("1. Add new student: ")
            print("2. Get full name of student: ")
            print("3. Get full details of the student: ")
            print("4. Change class of the student: ")
            print("5. Delete student: ")
            print("6. Display all student available: ")
            print("0. To return to the main menu: \n")

            try:
                selected = int(input("Select your choice: "))
            except ValueError:
                print("Invalid choice, Please enter the valid choice.")
                continue
            
            if selected == 1:
                print(school.add_student())

            elif selected == 2:
                print(school.get_full_name())

            elif selected == 3:
                print(school.get_full_details_of_student())

            elif selected == 4:
                print(school.change_class())

            elif selected == 5:
                print(school.delete_student())

            elif selected == 6:
                school.display_all_student()

            elif selected == 0:
                break
            else:
                print("Invalid input for student management! please try again....")

    elif choice == 2:
        while True:
            print("\n========== CLASSROOM MANAGEMENT ==========")
            print("1. Add new class.")
            print("2. Transfer student.")
            print("3. Show all student registed in the class.") 
            print("0. Return to the main menu.")

            try:
                selected = int(input("Enter your choice for the class management: "))
            except ValueError:
                print("Invalid choice for the class management.")
                continue

            if selected == 1:
                print(class_management.add_classroom())
            elif selected == 2:
                print(class_management.transfer_student())
            elif selected == 3:
                class_management.show_student_registered_inclass(school)
            elif selected == 0:
                break

    elif choice == 0:
        break
            



