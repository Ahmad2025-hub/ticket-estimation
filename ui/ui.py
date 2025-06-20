import csv
import requests
import streamlit as st

from core import ticket as t

import estimate

def ui():
    st.title("Ticket Estimation")

    name = st.text_input("Enter your name", "Guest")

    st.divider()

    with open("tickets.csv", "r") as file:
        tickets_csv = csv.DictReader(file)

        tickets = [ t.TicketEstimate(
            ticket_id=int(row['Issue ID']), 
            title=row['Title'],
            user_name=name,
            option=None,
            ) for row in tickets_csv ]

        for ticket in tickets:
            estimate.ui(ticket)
            st.divider()

        button = st.button("Submit Estimation")
        if button:
            for ticket in tickets:
                ticket.set_user_name(name)

            req = requests.post(
                "http://localhost:3000/ticket/submit_estimates",
                json={ "estimates": [ t.to_dict() for t in tickets ] }
            )

            if req.status_code != 200:
                st.error("Failed to submit estimates!")
                raise Exception(req.json())
            else:
                st.success("Estimates submitted successfully!")


if __name__ == "__main__":
    ui()
