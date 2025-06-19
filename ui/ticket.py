import streamlit as st
import typing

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

class Ticket:
    id: int
    title: str
    estimation: typing.Optional[int] = None
    def __init__(self, id, title):
        self.id = id
        self.title = title
    def estimate(self):
        est = st.pills(
            f"**#{self.id} - {self.title}**",
            ESTIMATION_OPTIONS.keys(),
            key=self.id,
        )

        if est is not None:
            self.estimation = ESTIMATION_OPTIONS[est]