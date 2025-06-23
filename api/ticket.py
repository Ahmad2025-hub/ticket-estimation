from typing import TypeAlias, Optional
from dataclasses import dataclass
from pydantic import BaseModel

ESTIMATION_OPTIONS: dict[str,int] = {
    ":material/coffee:": 0,
    "1": 1,
    "2": 2,
    "3": 3,
    "5": 5,
    "8": 8,
    "13": 13,
    "25": 25,
    "50": 50,
    "100": 100,
}

TicketID: TypeAlias = int
UserName: TypeAlias = str
NormalizedUserName: TypeAlias = str
EstimateOption: TypeAlias = int

class TicketEstimate(BaseModel):
    ticket_id: TicketID
    title: str
    user_name: UserName = ""
    option: Optional[EstimateOption] = None

    def __str__(self):
        return f"Ticket({self.ticket_id})"

    def to_dict(self):
        return {
            "ticket_id": self.ticket_id,
            "title": self.title,
            "user_name": self.user_name,
            "option": self.option,
        }

    def set_user_name(self, user_name: UserName):
        self.user_name = user_name

    def set_option(self, estimate_option: EstimateOption):
        self.option = estimate_option

class Estimate(BaseModel):
    user_name: UserName
    option: EstimateOption

class TicketSummary(BaseModel):
    ticket_id: TicketID
    title: str = ""
    estimates: dict[NormalizedUserName, Estimate] = {}

    def __str__(self):
        return f"Ticket({self.ticket_id})"

    def add_estimate(self, user_name: UserName, estimate: Estimate):
        user_name_normalized = normalize_user_name(user_name)
        self.estimates[user_name_normalized] = estimate


def normalize_user_name(user_name: UserName) -> NormalizedUserName:
    """Normalize the user name by stripping whitespace and converting to lowercase."""
    return user_name.strip().lower()
