from pymongo import MongoClient
import pandas as pd
from config.db_config import MONGO_CONFIG

def execute_mongo(collection_name):

    client = MongoClient(MONGO_CONFIG["host"])
    db = client[MONGO_CONFIG["database"]]

    collection = db[collection_name]

    data = list(collection.find())

    df = pd.DataFrame(data)

    client.close()

    return df