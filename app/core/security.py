from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict) -> str:
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes
    )

    to_encode["exp"] = expire

    return jwt.encode(
        to_encode, settings.jwt_secret or "", algorithm=settings.jwt_algorithm or ""
    )
    
def verify_token(token: str) -> dict | None:
    
    if not settings.jwt_secret:
        raise ValueError("JWT secret is not configured")
    if not settings.jwt_algorithm:
        raise ValueError("JWT Algorithm is not configured")
    try:
        return jwt.decode(
            token, settings.jwt_secret, algorithms=[settings.jwt_algorithm]
        )
    except JWTError:
        return None