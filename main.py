import csv
import os

def show_menu():
    print("\n--- Daily Expense Tracker ---")
    print("1. Add your expenses")
    print("2. Show all expenses")
    print("3. Total Expense")
    print("4. Delete Expense")
    print("5. CLose")

def add_expense():
    item = input("What did you buy? : ")
    amount = input("How much? : ")
    category = input("Category? (food / travel / shopping) : ")

    file_exists = os.path.exists("expenses.csv")

    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Item", "Amount", "Category"])
        writer.writerow([item, amount, category])

    print("Expense saved!")

def show_all_expenses():
    if not os.path.exists("expenses.csv"):
        print("There is no expenses now!")
        return

    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)  # For Heading skip
        for row in reader:
            print(f"{row[0]} - Rs.{row[1]} - {row[2]}")

def delete_expense():
    if not os.path.exists("expenses.csv"):
        print("There is nothing to delete!")
        return
    
    with open("expenses.csv", "r") as file:
        reader = list(csv.reader(file))
        header = reader[0]
        rows = reader[1:]
    
    if len(rows) == 0:
        print("No expense to delete!")
        return
    
    print("\nSelect expense to delete:")
    for i,row in enumerate (rows,start =1):
        print(f"{i}. {row[0]} - Rs. {row[1]} - {row[2]}")
    
    try:
        num = int(input("Enter number to delete:"))
        if 1 <= num <= len (rows) :
            deleted = rows.pop(num-1)
            with open("expenses.csv", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(header)
                writer.writerows(rows)
            print(f"Deleted: {deleted[0]}")
        else:
            print("Wrong Number!")
    except ValueError:
        print("Please enter a valid number!")

def show_total():
    total = 0
    if not os.path.exists("expenses.csv"):
        print("Total: Rs.0")
        return

    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            total = total + float(row[1])

    print(f"Total Expense is: Rs.{total}")

while True:
    show_menu()
    choice = input("Select Option From (1-5): ")

    if choice == "1":
        print("Adding Expenses...")
        add_expense()
    elif choice == "2":
        print("Showing the List...")
        show_all_expenses()
    elif choice == "3":
        print("Showing total expense of the day...")
        show_total()
    elif choice == "4":
        print("Deleting the Expenses=...")
        delete_expense()
    elif choice == "5":
        print("Bye! Tracker closed...")
        break
    else:
        print("Wrong Option! Please select from 1 to 5...")