from pymongo import MongoClient
from datetime import datetime
#Connecting to MOngoDB

client - MongoClient ("mongodb: //localhost:27017/")
db = client["expense_db"]
expenses = db["expenses"]
print("Connected to MongoDB : expense_db.expenses ")