from pymongo import MongoClient

def get_db_handle(db_name,host):
    client = MongoClient(host)
    db = client[db_name]

    return db, client

def get_collection_handle(db,collection):
    return db[collection]