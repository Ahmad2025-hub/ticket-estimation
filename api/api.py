from core import ticket as t

from fastapi import FastAPI
import uvicorn

app = FastAPI()

tickets: dict[t.TicketID, t.TicketSummary] = dict()

@app.post("/ticket/{ticket_id}/submit_estimate")
def ticket_submit_estimate(ticket_id: int, estimate: t.TicketEstimate):    
    if ticket_id != estimate.ticket_id:
        return {"error": "Ticket ID mismatch"}

    if ticket_id not in tickets:
        tickets[ticket_id] = t.TicketSummary(ticket_id=ticket_id, title=estimate.title, estimates={})
    
    opt = estimate.option
    if opt is not None:
        tickets[ticket_id].add_estimate(
            estimate.user_name, 
            t.Estimate(user_name=estimate.user_name, option=opt)
            )
    
    return {}

@app.post("/ticket/submit_estimates")
def ticket_submit_estimates(estimates: list[t.TicketEstimate]):    
    for est in estimates:
        if est.ticket_id not in tickets:
            tickets[est.ticket_id] = t.TicketSummary(ticket_id=est.ticket_id, title=est.title, estimates={})
        opt = est.option
        if opt is not None:
            tickets[est.ticket_id].add_estimate(est.user_name, t.Estimate(user_name=est.user_name, option=opt))
    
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