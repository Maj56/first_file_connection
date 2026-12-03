
def add_expense(expense):
     while True:
          c = input("Enter the category: ").strip()
          if c == "":
               print("Input category.")
               continue

          while True:
               try:
                    b = float(input("Enter the amount: ").strip())
                    a = round(b, 2)
                    if a <= 0 or a == "":
                         print("Enter a valid number.")
                         continue
                    # if a == "":
                    #      print("Enter the right amount")
                    
                    break
               except ValueError:
                    print("Enter the right amount")

          while True:
               d = input("Enter description: ")
               if d == "":
                    print("No discription")
                    print("1. Continue")
                    print("2. Back")
                    opt = input("Enter: ")
                    if opt == "1":
                         continue
                    elif opt == "2":
                         break
                    if opt != "1" and opt != "2":
                         print("Wrong input")
                         break
               else:
                    break
          details = {
               "Category": c,
               "Amount": a,
               "Description": d,
          }
          expense.append(details)
          print(f"Category: ",c)
          print(f"Amount: ",a)
          print(f"Description: ",d)
          print("Expenses saved")
          return expense