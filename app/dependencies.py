"""Зависимости: собирают сервис для эндпоинтов."""

from fastapi import Depends

from app.config import Settings, get_settings
from app.repository import TicketRepository
from app.service import TicketService

# One repository for the whole process, so data survives between requests
_repository = TicketRepository()


def get_repository() -> TicketRepository:
    return _repository


def get_service(
    repository: TicketRepository = Depends(get_repository),
    settings: Settings = Depends(get_settings),
) -> TicketService:
    return TicketService(repository, settings)
