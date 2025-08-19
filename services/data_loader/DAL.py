import pymongo
class DataLoader:
    @staticmethod
    def data_loader():
        client = pymongo.MongoClient("mongodb://localhost:27017/")
        db = client["enemy_soldiers"]
        return db






