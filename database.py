from dotenv import load_dotenv
import os
from pymongo import MongoClient

load_dotenv()  # penting! untuk memuat isi .env

client = MongoClient(os.getenv("MONGODB_URI"))
db_name = os.getenv("DATABASE_NAME")

if not db_name:
    raise ValueError("❌ DATABASE_NAME tidak ditemukan di file .env")

db = client[db_name]
