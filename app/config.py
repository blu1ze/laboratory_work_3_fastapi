"""Настройки сервиса."""

from functools import lru_cache

from pydantic import BaseModel


# Page size limits for the ticket list
class Settings(BaseModel):
    default_page_size: int = 5
    max_page_size: int = 20


# One shared Settings object for the whole application
@lru_cache
def get_settings() -> Settings:
    return Settings()
