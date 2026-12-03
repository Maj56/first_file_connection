def view_all(expense):
    for item in expense:
        print(f"\n-------Category: {item["Category"]}-------")
        print(f"Amount: {item["Amount"]}")
        print(f"Description: {item["Description"]}\n")