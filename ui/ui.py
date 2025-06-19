import csv
import streamlit as st
from ticket import Ticket

def ui():
    st.title("Ticket Estimation")

    name = st.text_input("Enter your name", "Guest")

    st.divider()

    with open("tickets.csv", "r") as file:
        tickets_csv = csv.DictReader(file)

        tickets = [Ticket(int(row['Issue ID']), row['Title']) for row in tickets_csv]

        for t in tickets:
            t.estimate()
            st.divider()

        button = st.button("Submit Estimation")
        if button:
            st.success(f"Estimation for tickets submitted by {name}!")
            st.error("Please select an estimation before submitting.")


if __name__ == "__main__":
    ui()
