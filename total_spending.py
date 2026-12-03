def total_spend(expense):
    total = 0
    for item in expense:
        print(f"\nCategory: {item["Category"]}")
        print(f"Amount: {item["Amount"]}")
        print(f"{item["Description"]}")
        total += item["Amount"]
    print(f"\nTotal_expense: {total}")