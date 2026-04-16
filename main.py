from erp import ERP

erp = ERP()

while True:
    print("\n===== ERP PORTAL =====")
    print("1. Add Student")
    print("2. Add Subjects")
    print("3. Register Subject")
    print("4. View Timetable")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        sid = input("Student ID: ")
        name = input("Student Name: ")
        erp.add_student(sid, name)

    elif choice == "2":
        erp.add_subjects()

    elif choice == "3":
        sid = input("Student ID: ")
        if not erp.courses:
            print("No subjects available")
            continue

        print("Available subjects:", ", ".join(erp.courses.keys()))
        code = input("Subject code: ")
        erp.register_course(sid, code)

    elif choice == "4":
        sid = input("Student ID: ")
        erp.view_timetable(sid)

    elif choice == "5":
        print("Exiting ERP...")
        break

    else:
        print("Invalid choice")