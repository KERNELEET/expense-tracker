from add import addtask
from view import viewtask
from update import updatetask
from delete import deletetask

def main():
    while True:
        print("=====================================")
        print("============Expense Tracker==========")
        print("=====================================")
        print("Options:")
        print("Press 1 To Add Expense")
        print("Press 2 To View Expense")
        print("Press 3 To Update Expense")
        print("Press 4 To Delete Expense")
        print("Press 5 To Exit")

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":
            addtask()
        elif choice == "2":
            viewtask()
        elif choice == "3":
            updatetask()
        elif choice == "4":
            deletetask()
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
