# from pymongo import MongoClient
# from dotenv import load_dotenv
# import os
#
# load_dotenv()
#
# MONGO_URI = os.getenv("MONGO_URI")
#
# client = MongoClient(MONGO_URI)
# db = client["chisco_db"]
#
# customers_collection = db["customers"]
# tickets_collection = db["tickets"]
# vehicles_collection = db["vehicles"]
# routes_collection = db["routes"]
# payments_collection = db["payments"]
# seats_collection = db["seats"]



from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")

client = MongoClient(MONGO_URL)
db = client[DATABASE_NAME]

