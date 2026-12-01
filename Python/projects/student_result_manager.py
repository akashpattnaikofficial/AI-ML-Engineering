student = {}

while True:
    print ("\n----- Student Result Management System -----")
    print ("1. Add Student")
    print ("2. View Student")   
    print ("3. Check Result")
    print ("4. Exit")

    choice = int(input("Enter your choice : "))

    #add student
    if choice == 1:
        name = input("Enter student name: ")
        marks = float(input("Enter student marks: "))
        student[name] = marks
        print(f"Student {name} added successfully!")

    #view student
    elif choice == 2:
        if not student:
            print("No student records found.")
        else:
            for name , marks in student.items():
                print(f"Name: {name}, Marks: {marks}")

    #check result
    elif choice == 3:
        name = input("Enter student name: ")

        if name in student:
            marks = student[name]
            if marks >= 50:
                print(f"{name} has passed with {marks} marks.")
            else:
                print(f"{name} has failed with {marks} marks.")

        else:
            print(f"No record found for student {name}.")

    #exit
    elif choice == 4:
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")