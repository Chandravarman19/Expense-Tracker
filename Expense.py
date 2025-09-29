from pymongo import MongoClient
from datetime import datetime
#Connecting to MOngoDB

client = MongoClient("mongodb://localhost:27017/")
db = client["expense_db"]
expenses = db["expenses"]
print("Connected to MongoDB : expense_db.expenses ")

def add_expense():
    try:
        amount= float(input("Enter amount:"))
        category = input("Enter category (food, travel, shopping, etc....):").strip()
        note = input("Enter note (optional):").strip()
        date = datetime.now()

        expense = {
            "amount" : amount,
            "category": category,
            "note":note,
            "date": date
        }
        expenses.insert_one(expense)
        print("Expense saved Successfully")
    except ValueError:
        print("Please enter a valid amount")
        
def view_expenses():
    print("\n -----All Expenses-----")
    for exp in expenses.find().sort("date", -1):
        print(f"{exp['date'].strftime('%Y-%m-%d %H:%M')} | {exp['category']} | {exp['amount']} |{exp.get('note', '')}")

def monthly_summary():
    pipeline = [
        {
            "$group":{
                "_id": "$category",
                "total": {"$sum": "$amount"}
            }
        }
    ]

    print ("\n  --- Monthly Summary ----")
    for result in expenses.aggregate (pipeline):
        print(f"{result['_id']}: ${result['total']}")

def main():
    while True:
        print("\n Expense Tracker")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Monthly Summary")
        print("4.Exit")

        choice = input("Enter choice:")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_summary()
        elif choice == "4":
            print("GoodBye")
            break
        else:
            print("Invalid choice, try again")

main()
