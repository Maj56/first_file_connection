from impor import *
while True:
    print("--------------> Welcome <----------------")
    print("What will you like to do\n")
    print("1. Add an expenses")
    print("2. View all expenses")
    print("3. Calculate total spending")
    print("4. Calculate spending by category")
    print("5. Delete an expense")
    print("6. Exit")
    option = input("Enter number: ")

    if  option == "1":          
        expense = load_file()

        expense = add_expense(expense)
        save_file(expense)
    elif option == "2":
        expense = load_file()
        view_all(expense)
    elif option == "3":
        expense = load_file()
        total_spend(expense)
    elif option == "4":
        expense = load_file()
        category_spend(expense)
    elif option == "5":
        while True:
            expense = load_file()
            delet = input("\nEnter category to delete or enter to go back: ")
            if delet == "":
                break
            result = delete_expense(expense, delet)
            save_file(result)
    elif option == "6":
        break
    else:
        print("Enter number from 1 - 6")

    