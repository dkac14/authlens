from pymongo import MongoClient
from app.core.config import settings

if not settings.mongodb_uri:
    raise ValueError("MONGODB_URI is not set")

client = MongoClient(host=settings.mongodb_uri)

if not settings.database_name:
    raise ValueError("DATABASE_NAME is not set")

db = client[settings.database_name]