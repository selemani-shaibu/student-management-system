from models.student import StudentManagement

school = StudentManagement()


while True:
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. STUDENT MANAGEMENT.")

    choice = int(input("Enter your choice: "))


    if choice == 1:
        while True:
            print("\n========= STUDENT MANAGEMENT =======")
            print("1. Add new student: ")
            print("2. Get full name of student: ")
            print("3. Get full details of the student: ")
            print("4. Change class of the student: ")
            print("5. Delete student: ")
            print("6. Display all student available: ")
            print("0. To return to the main menu: ")


            selected = int(input("Select your choice: "))
            if selected == 1:
                print(school.add_student())

            elif selected == 2:
                admission_number  = input("Enter the admission number of the student: ")
                print(school.get_full_name(admission_number))

            elif selected == 3:
                admission_number = input("Enter the admission number of the student: ")
                school.get_full_details_of_student(admission_number)

            elif selected == 4:
                admission_number = input("Enter the admission number of the student: ")
                new_class  = input("Enter the class of the student: ")
                school.change_class(admission_number, new_class)

            elif selected == 5:
                admission_number = input("Enter the admission number of student: ")
                print(school.delete_student(admission_number))

            elif selected == 6:
                school.display_all_student()

            elif selected == 0:
                break
            else:
                print("Invalid input for student management! please try again....")

            



