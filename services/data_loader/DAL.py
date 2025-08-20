import pymongo
from services.data_loader.record_structure import Soldier

class DataLoader:

    @staticmethod
    def data_loader():
        client = pymongo.MongoClient("mongodb://localhost:27017")
        db = client["enemy_soldiers"]
        return db

    @staticmethod
    def read_data():
        db = DataLoader.data_loader()
        collections = db["soldier_details"]
        data = collections.find({},{"_id":0})
        return list(data)

    @staticmethod
    def insert_document(data: Soldier):
        db = DataLoader.data_loader()
        collections = db["soldier_details"]
        new_collections = collections.insert_one(data.__dict__)
        return new_collections.acknowledged

    @staticmethod
    def update_data(id: int,data: dict):
        db = DataLoader.data_loader()
        collections = db["soldier_details"]
        update_document = collections.update_one({"ID":id},{"$set":data})
        return update_document.acknowledged

    @staticmethod
    def delete_document(id: int):
        db = DataLoader.data_loader()
        collections = db["soldier_details"]
        delete_document = collections.delete_one({"ID":id})
        return delete_document.acknowledged









