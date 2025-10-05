import os

doc_path = os.path.expanduser("~/Documents")
if not os.path.exists(doc_path):
    os.makedirs(doc_path)

while True:
    # Display the main menu
    print("\n==== Main Menu ====\n" +
          "1. Register Student\n" +
          "2. Open Student Record\n" +
          "3. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("\n==== Student Registration ====")
            student_id = int(input("Student No: "))
            lname = input("Last Name: ")
            fname = input("First Name: ")
            middle_initial = input("Middle Initial: ")
            course = input("Program: ")
            age = input("Age: ")
            sex = input("Gender: ")
            birth_date = input("Birthday (MM/DD/YYYY): ")
            contact_number = input("Contact Number: ")

            student_info = [
                f"Student No.: {student_id}",
                f"Full Name: {lname.capitalize()}, {fname.capitalize()} {middle_initial.capitalize()}.",
                f"Program: {course.upper()}",
                f"Age: {age}",
                f"Gender: {sex.capitalize()}",
                f"Birthday: {birth_date}",
                f"Contact No.: {contact_number}"
            ]

            # Save student info to a text file
            record_file = os.path.join(doc_path, f"{student_id}.txt")
            with open(record_file, "w") as file:
                for line in student_info:
                    file.write(line + "\n")

            print(f"Student record saved to {record_file}")

        elif choice == 2:
            print("\n==== Open Student Record ====")
            student_id = input("Enter Student No: ")
            record_file = os.path.join(doc_path, f"{student_id}.txt")
            try:
                with open(record_file, "r") as file:
                    print("\n==== Student Record ====")
                    for line in file:
                        print(line.strip())
            except FileNotFoundError:
                print("Error: Student record not found.")

        elif choice == 3:
            print("Goodbye!")
            break

        else:
            print("Please enter a valid option (1-3).")

    except ValueError:
        print("Invalid input. Please enter a valid number.")
