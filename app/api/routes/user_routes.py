from fastapi import APIRouter, Depends, status

from app.api.dependencies.auth_dependencies import get_current_user
from app.schemas.user_schema import UserResponse
from app.utils.serializers import serialize_user

router = APIRouter()

@router.get(
    "/users/me",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
def get_me(current_user=Depends(get_current_user)):
    return serialize_user(current_user)