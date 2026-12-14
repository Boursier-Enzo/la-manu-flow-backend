from fastapi import FastAPI

from app.features.auth.router import router as auth_router

app = FastAPI(title="LaManuFlow API")

app.include_router(auth_router)
