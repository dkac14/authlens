import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    # App
    app_name: str | None = os.getenv("APP_NAME")
    environment: str | None = os.getenv("ENV")

    # Database
    mongodb_uri: str | None = os.getenv("MONGODB_URI")
    database_name: str | None = os.getenv("DATABASE_NAME")

    # Security
    jwt_secret: str | None = os.getenv("JWT_SECRET_KEY")
    jwt_algorithm: str | None = os.getenv("JWT_ALGORITHM")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))


# instancia global
settings = Settings()