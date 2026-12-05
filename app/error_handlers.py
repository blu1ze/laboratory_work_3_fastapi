"""Превращает исключения сервиса в HTTP-ответы."""

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.exceptions import InvalidStatusTransitionError, TicketNotFoundError


# Missing ticket -> 404
def handle_not_found(request: Request, exc: TicketNotFoundError) -> JSONResponse:
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": str(exc)})


# Forbidden status change -> 409
def handle_invalid_transition(request: Request, exc: InvalidStatusTransitionError) -> JSONResponse:
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": str(exc)})


# Connect both handlers to the application
def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(TicketNotFoundError, handle_not_found)
    app.add_exception_handler(InvalidStatusTransitionError, handle_invalid_transition)
