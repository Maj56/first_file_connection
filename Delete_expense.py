def delete_expense(expense, delete):

    update = []
    found = False
    enter = input("Enter this description: ")

    for item in expense:
        if item["Category"] == delete and item["Description"] == enter:
            found = True
        else:
            update.append(item)
    if found:
        print("Category deleted successfully.")
    else:
        print("Category or description not found.")

    return update
