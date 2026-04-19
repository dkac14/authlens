from fastapi import FastAPI

from app.api.routes.auth_routes import router as auth_router
from app.api.routes.user_routes import router as user_router
from app.api.routes.health_route import router as health_router

app = FastAPI(title="AuthLens API")

# Registrar rutas
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(user_router)