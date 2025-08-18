from student import Student
import file_handler
import utils

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    s = Student(roll, name, course)
    file_handler.save_student(s)
    print("Student added successfully!")

def view_students():
    students = file_handler.read_students()
    if not students:
        print("No records found.")
    else:
        print("Student Records")
        for stu in students:
            print(stu.strip())

def search_student():
    roll = input("Enter Roll No to search: ")
    students = file_handler.read_students()
    found = False
    for stu in students:
        if stu.startswith(roll + ","):
            print(" Found:", stu.strip())
            found = True
            break
    if not found:
        print(" Student not found.")

def delete_student():
    roll = input("Enter Roll No to delete: ")
    file_handler.delete_student(roll)
    print("Student deleted (if existed).")

def main():
    while True:
        utils.print_menu()
        choice = input("Enter choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.")
if __name__ == "__main__":
    main()
