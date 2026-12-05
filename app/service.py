"""Сервис: бизнес-правила работы с тикетами."""

from datetime import datetime, timezone

from app.config import Settings
from app.exceptions import InvalidStatusTransitionError
from app.repository import TicketRepository
from app.schemas import (
    ALLOWED_TRANSITIONS,
    Priority,
    Ticket,
    TicketCreate,
    TicketPage,
    TicketStatus,
    TicketUpdate,
)

# Priority order from the lowest to the highest
PRIORITY_RANK = {
    Priority.low: 0,
    Priority.normal: 1,
    Priority.high: 2,
    Priority.urgent: 3,
}


class TicketService:
    def __init__(self, repository: TicketRepository, settings: Settings) -> None:
        self._repository = repository
        self._settings = settings

    # The server sets id, status and creation time
    def create_ticket(self, payload: TicketCreate) -> Ticket:
        ticket = Ticket(
            id=self._repository.next_id(),
            title=payload.title,
            description=payload.description,
            priority=payload.priority,
            status=TicketStatus.open,
            assignee=payload.assignee,
            created_at=datetime.now(timezone.utc),
        )
        return self._repository.add(ticket)

    def get_ticket(self, ticket_id: int) -> Ticket:
        return self._repository.get(ticket_id)

    # Sort the whole list first, then cut out one page
    def list_tickets(
        self,
        sort_by: str,
        order: str,
        page: int,
        page_size: int | None,
    ) -> TicketPage:
        if page_size is None:
            page_size = self._settings.default_page_size
        page_size = min(page_size, self._settings.max_page_size)

        # The id breaks ties between equal values
        def sort_key(ticket: Ticket) -> tuple:
            if sort_by == "priority":
                return PRIORITY_RANK[ticket.priority], ticket.id
            return ticket.created_at, ticket.id

        tickets = sorted(
            self._repository.list_all(),
            key=sort_key,
            reverse=order == "desc",
        )
        start = (page - 1) * page_size
        return TicketPage(
            items=tickets[start:start + page_size],
            total=len(tickets),
            page=page,
            page_size=page_size,
        )

    # Check the status change before anything is saved
    def update_ticket(self, ticket_id: int, changes: TicketUpdate) -> Ticket:
        ticket = self._repository.get(ticket_id)
        # Only the fields that the client actually sent
        data = changes.model_dump(exclude_unset=True)

        new_status = data.get("status")
        if new_status is not None and new_status not in ALLOWED_TRANSITIONS[ticket.status]:
            raise InvalidStatusTransitionError(ticket.status, new_status)

        return self._repository.update(ticket.model_copy(update=data))

    def delete_ticket(self, ticket_id: int) -> None:
        self._repository.delete(ticket_id)
