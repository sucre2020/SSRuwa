from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

db_username = os.getenv("DB_USERNAME")
db_password = os.getenv("DB_PASSWORD")

client = MongoClient(f"mongodb+srv://{db_username}:{db_password}@cluster0.yoczwia.mongodb.net/water?retryWrites=true&w=majority&appName=Cluster0")

db = client["water"]

customers_collection = db["customersh20"]

customers_collection.create_index("username", unique=True)
customers_collection.create_index("email", unique=True)
customers_collection.create_index("phone_number", unique=True)

def test_connection():
    try:
        client.admin.command('ping')
        print("Connected to MongoDB successfully!")
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")

#run only when executed
if __name__ == "__main__":
    test_connection()