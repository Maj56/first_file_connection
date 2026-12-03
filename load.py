from impor import *

def load_file():
    try:
        with open("expense.json", "r") as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        print("Expense file not found")
        return False
    except json.JSONDecodeError:
        print("The JSON file contains invalid or empty file")
        return False