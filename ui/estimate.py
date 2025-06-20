import streamlit as st
from core import ticket as t

def ui(ticket: t.TicketEstimate):
    est = st.pills(
        f"**#{ticket.ticket_id} - {ticket.title}**",
        t.ESTIMATION_OPTIONS.keys(),
        key=ticket.ticket_id,
    )

    if est is not None:
        ticket.set_option(t.ESTIMATION_OPTIONS[est])