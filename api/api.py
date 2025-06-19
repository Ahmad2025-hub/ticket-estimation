from typing import TypeAlias
from dataclasses import dataclass

from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

TicketID: TypeAlias = int
UserName: TypeAlias = str
NormalizedUserName: TypeAlias = str
EstimationOption: TypeAlias = int

@dataclass
class TicketEstimation(BaseModel):
    ticket_id: TicketID
    user_name: UserName
    estimation: EstimationOption

def normalize_user_name(user_name: UserName) -> NormalizedUserName:
    """Normalize the user name by stripping whitespace and converting to lowercase."""
    return user_name.strip().lower()

class Ticket:
    id: TicketID
    estimates: dict[NormalizedUserName, TicketEstimation]

    def __init__(self, ticket_id: TicketID):
        self.ticket_id = ticket_id
        self.estimates = {}

    def __repr__(self):
        return f"Ticket({self.ticket_id})"

    def add_estimation(self, user_name: UserName, estimation: TicketEstimation):
        user_name_normalized = normalize_user_name(user_name)
        self.estimates[user_name_normalized] = estimation

tickets: dict[TicketID, Ticket] = dict()

@app.post("/ticket/{ticket_id}/submit_estimate")
def ticket_submit_estimate(ticket_id: int, estimation: TicketEstimation):    
    if ticket_id != estimation.ticket_id:
        return {"error": "Ticket ID mismatch"}

    if ticket_id not in tickets:
        tickets[ticket_id] = Ticket(ticket_id)
    tickets[ticket_id].add_estimation(estimation.user_name, estimation)
    
    return {}

@app.post("/ticket/submit_estimates")
def ticket_submit_estimates(estimates: list[TicketEstimation]):    
    for est in estimates:
        if est.ticket_id not in tickets:
            tickets[est.ticket_id] = Ticket(est.ticket_id)
        tickets[est.ticket_id].add_estimation(est.user_name, est)
    
    return {}

@app.get("/ticket/estimates")
def tickets_get_estimates():
    return {
        "tickets": [
            {
                "ticket_id": ticket.ticket_id,
                "estimations": list(ticket.estimates.values()),
            } for ticket in tickets.values()
        ]
    }

@app.get("/ticket/{ticket_id}/estimates")
def ticket_get_estimations(ticket_id: int):
    if ticket_id not in tickets:
        return {"error": "Ticket not found"}

    ticket = tickets[ticket_id]
    return {
        "ticket_id": ticket.ticket_id,
        "estimations": list(ticket.estimates.values())
    }

if __name__ == "__main__":
    config = uvicorn.Config("api:app", port=3000, log_level="info") 
    server = uvicorn.Server(config)
    server.run()