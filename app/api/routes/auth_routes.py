from fastapi import APIRouter, status
from app.services.auth_service import AuthService
from app.schemas.token_schema import TokenResponse
from app.schemas.auth_schema import UserCreate, UserLogin
from app.database.mongodb import db
from app.repositories.user_repository import UserRepository

router = APIRouter()

user_repo = UserRepository(db)
auth_service = AuthService(user_repo)

@router.post("/auth/register")
def register(user: UserCreate):
    return auth_service.register(user)

@router.post("/auth/login", response_model=TokenResponse,
             status_code=status.HTTP_200_OK)
def login(user: UserLogin):
    return auth_service.login(user)

    