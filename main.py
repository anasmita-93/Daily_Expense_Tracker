import csv
import os

def show_menu():
    print("\n--- Daily Expense Tracker ---")
    print("1. Add your expenses")
    print("2. Show all expenses")
    print("3. Total Expense")
    print("4. CLose")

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
    choice = input("Select Option From (1-4): ")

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
        print("Bye! Tracker closed...")
        break
    else:
        print("Wrong Option! Please select from 1 to 4...")