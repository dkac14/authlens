def serialize_user(user: dict) -> dict:
    return {
        "email": user["email"],    
        "is_active": user["is_active"]
            }