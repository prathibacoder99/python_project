from notes import add_note, view_notes, delete_note
from tasks import add_task, view_tasks, check_reminders
from file_organizer import organize_files

def main():
    while True:
        print("\n===== Smart Personal Assistant =====")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Delete Note")
        print("4. Add Task")
        print("5. View Tasks")
        print("6. Check Reminders")
        print("7. Organize Files")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Title: ")
            content = input("Content: ")
            add_note(title, content)
        elif choice == "2":
            view_notes()
        elif choice == "3":
            title = input("Title to delete: ")
            delete_note(title)
        elif choice == "4":
            task = input("Task: ")
            deadline = input("Deadline (YYYY-MM-DD): ")
            add_task(task, deadline)
        elif choice == "5":
            view_tasks()
        elif choice == "6":
            check_reminders()
        elif choice == "7":
            path = input("Enter folder path: ")
            organize_files(path)
        elif choice == "0":
            print(" Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
