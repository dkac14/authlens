from bson import ObjectId

class UserRepository:

    def __init__(self, db):
        self.collection = db["users"]

    def get_by_email(self, email: str):
        return self.collection.find_one({"email": email})

    def create_user(self, user_data: dict):
        return self.collection.insert_one(user_data)
    
    
    def get_by_id(self, user_id: str):
        return self.collection.find_one({"_id": ObjectId(user_id)})