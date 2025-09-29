from pymongo import MongoClient
from datetime import datetime
#Connecting to MOngoDB

client - MongoClient ("mongodb: //localhost:27017/")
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
        expenses.insert_one(expense)\
        print("Expense saved Successfully")
    except ValueError:
        print("Please enter a valid amount")
        
def view_expenses():
    print("\n -----All Expenses-----")
    for exp in expenses.find().sort()("date", -1):
        print(f"{exp['date'].strftime('%y-%m-%d %h:%M')} | {exp['category']} | {exp['amount']} |{exp.get('note', '')}")

def monthly_summary():
    pipeline = [
        {
            "group":{
                "_id": "$category",
                "total": {"$sum": "$amount"}
            }
        }
    ]

    print ("\n  --- Monthly Summary ----")
    for result in expenses.aggregate (pipeline):
        print(f"{result['_id']}: ${result['total']}")
        
