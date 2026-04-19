from app.core.security import hash_password, verify_password, create_access_token
from fastapi import HTTPException, status
from app.utils.serializers import serialize_user

class AuthService:

    def __init__(self, user_repository):
        self.user_repository = user_repository
    
    def register(self, user_data):

        if existing_user := self.user_repository.get_by_email(user_data.email):
# sourcery skip: raise-specific-error
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail="User already exists")

        hashed_password = hash_password(user_data.password)

        user_dict = {
            "email": user_data.email,
            "hashed_password": hashed_password,
            "is_active": True
        }

        result = self.user_repository.create_user(user_dict)

        new_user = {
            "id": str(result.inserted_id),
            "email": user_data.email,
            "is_active": True
        }
        
        return serialize_user(new_user)
        
    def login(self, user_data):

        user = self.user_repository.get_by_email(user_data.email)

        if not user:
# sourcery skip: raise-specific-error
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                detail="Invallid credentials")

        if not verify_password(user_data.password, user["hashed_password"]):
# sourcery skip: raise-specific-error
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                detail="Invalid credentials")

        token = create_access_token({"sub": str(user["_id"])})

        return {
            "access_token": token,
            "token_type": "bearer"
        }