from impor import*
def save_file(myfile):
    with open("expense.json", "w") as file:
        json.dump(myfile, file, indent=4)
    