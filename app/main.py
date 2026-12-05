"""Точка входа: создаёт приложение и подключает модули."""

from fastapi import FastAPI

from app.error_handlers import register_error_handlers
from app.router import router

app = FastAPI(title="HelpDesk Lite")
register_error_handlers(app)
app.include_router(router)
