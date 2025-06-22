from core import ticket as t

import os

from fastapi import FastAPI, status, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

app = FastAPI()

tickets: dict[t.TicketID, t.TicketSummary] = dict()

class SubmitEstimateBody(BaseModel):
    estimate: t.TicketEstimate

@app.post("/ticket/{ticket_id}/submit_estimate")
def ticket_submit_estimate(ticket_id: int, body: SubmitEstimateBody):
    if ticket_id != body.estimate.ticket_id:
        return {"error": "Ticket ID mismatch"}

    if ticket_id not in tickets:
        tickets[ticket_id] = t.TicketSummary(ticket_id=ticket_id, title=body.estimate.title, estimates={})

    opt = body.estimate.option
    if opt is not None:
        tickets[ticket_id].add_estimate(
            body.estimate.user_name,
            t.Estimate(user_name=body.estimate.user_name, option=opt)
            )
    return Response(status_code=status.HTTP_201_CREATED)

class SubmitEstimatesBody(BaseModel):
    estimates: list[t.TicketEstimate]

@app.post("/ticket/submit_estimates")
def ticket_submit_estimates(body: SubmitEstimatesBody):
    for est in body.estimates:
        if est.ticket_id not in tickets:
            tickets[est.ticket_id] = t.TicketSummary(ticket_id=est.ticket_id, title=est.title, estimates={})
        opt = est.option
        if opt is not None:
            tickets[est.ticket_id].add_estimate(est.user_name, t.Estimate(user_name=est.user_name, option=opt))
    return Response(status_code=status.HTTP_201_CREATED)

@app.post("/login")
def login(secret: str | None):
    if secret == "" or secret != os.environ.get('ESTIMATES_SECRET', ""):
        return Response(status_code=status.HTTP_401_UNAUTHORIZED)
    response = Response()
    response.set_cookie(key="secret", value=secret)
    return response

@app.get("/ticket/estimates")
def tickets_get_estimates(secret: str | None):
    if secret == "" or secret != os.environ.get('ESTIMATES_SECRET', ""):
        return Response(status_code=status.HTTP_401_UNAUTHORIZED)

    return {
        "tickets": [
            {
                "ticket_id": ticket.ticket_id,
                "title": ticket.title,
                "estimates": list(ticket.estimates.values()),
            } for ticket in tickets.values()
        ]
    }

@app.get("/ticket/{ticket_id}/estimates")
def ticket_get_estimations(ticket_id: int, secret: str | None):
    if secret == "" or secret != os.environ.get('ESTIMATES_SECRET', ""):
        return Response(status_code=status.HTTP_401_UNAUTHORIZED)

    if ticket_id not in tickets:
        return {"error": "Ticket not found"}

    ticket = tickets[ticket_id]

    return {
        "ticket_id": ticket.ticket_id,
        "estimations": list(ticket.estimates.values())
    }

origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    config = uvicorn.Config("api:app", port=os.environ.get('PORT') or 3000, log_level="info")
    server = uvicorn.Server(config)
    server.run()
