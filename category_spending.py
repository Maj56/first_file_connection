def category_spend(expense):
    categories = {}
    for item in expense:
        category = item["Category"]
        amount = item["Amount"]
        description = item["Description"]

        if category not in categories:
            categories[category] = {
                "Total": 0,
                "Description": []
            }
        categories[category]["Total"] += amount
        categories[category]["Description"].append(description)
    for categor, details in categories.items():
        print(f"\nCategory: {categor}")
        print(f"\nTotal: {details['Total']}")
        for item in details["Description"]:
            print(f"-{item}")
    