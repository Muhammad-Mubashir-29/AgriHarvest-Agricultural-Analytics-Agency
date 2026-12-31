
from pymongo import MongoClient
from app.core.config import settings


client = None
database = None


def connect_to_mongo():

    global client, database

    client = MongoClient(settings.MONGODB_URL)

    client.admin.command("ping")

    database = client[settings.DATABASE_NAME]

    print("MongoDB Connected Successfully!")


def close_mongo_connection():

    global client, database

    if client is not None:
        client.close()
        client = None
        database = None

        print("MongoDB Connection Closed!")


def get_database():

    if database is None:
        raise RuntimeError("Database is not connected!")

    return database
