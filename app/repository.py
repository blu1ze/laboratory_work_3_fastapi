"""Репозиторий: хранит тикеты в памяти процесса."""

from app.exceptions import TicketNotFoundError
from app.schemas import Ticket


class TicketRepository:
    def __init__(self) -> None:
        self._tickets: dict[int, Ticket] = {}
        self._next_id = 1

    # Save a new ticket under its id
    def add(self, ticket: Ticket) -> Ticket:
        self._tickets[ticket.id] = ticket
        return ticket

    # Return the ticket or raise if there is no such id
    def get(self, ticket_id: int) -> Ticket:
        if ticket_id not in self._tickets:
            raise TicketNotFoundError(ticket_id)
        return self._tickets[ticket_id]

    def list_all(self) -> list[Ticket]:
        return list(self._tickets.values())

    # Replace an existing ticket
    def update(self, ticket: Ticket) -> Ticket:
        self.get(ticket.id)
        self._tickets[ticket.id] = ticket
        return ticket

    def delete(self, ticket_id: int) -> None:
        self.get(ticket_id)
        del self._tickets[ticket_id]

    # Ids grow and are never reused
    def next_id(self) -> int:
        ticket_id = self._next_id
        self._next_id += 1
        return ticket_id
