from fastapi import FastAPI
from app.delivery.router.webhook_router import router

app = FastAPI(
    title="Nistula Guest Messaging Service",
    version="1.0.0"
)

app.include_router(router)