from datetime import date

import streamlit as st

from query_selectes import (
    select_count_no_of_record,
    select_list_of_tickers_gt_5B,
    select_stock_specific_value,
)

# --------------------------------------
# -----select_stock_specific_value()----
# --------------------------------------
st.title("Select OHCL from a single stock")

chosen_ticker = st.text_input("Enter ticker")
if chosen_ticker:
    st.write("You entered:", chosen_ticker)

chosen_date = st.date_input("What date?", date.today(), key="date1")
st.write("You've chosen':", chosen_date)

chosen_table = st.selectbox(
    "Choose a table:",
    ("stock_data", "ytd_best", "ytd_worst"),
    index=None,
    placeholder="Select a table...",
)
st.write("You selected:", chosen_table)

chosen_OHCL = st.selectbox(
    "Choose from OHCL:",
    ("Open", "High", "Close", "Low"),
    index=None,  # Optional: No default selection
    placeholder="Select OHCL...",  # Optional: Show placeholder text
)
st.write(f"You selected:", chosen_OHCL)

if st.button("Select specific price"):
    if chosen_ticker and chosen_date and chosen_table and chosen_OHCL:
        st.write(
            select_stock_specific_value(
                chosen_table, chosen_ticker, chosen_date, chosen_OHCL
            )
        )


# --------------------------------------
# -----select_count_no_of_record(specific_date)----
# --------------------------------------
st.write("-----------------------")
st.title("Display number of tickers for specific date")

chosen_date_number_of_records = st.date_input(
    "What date?", date.today(), key="date__number_of_records"
)
st.write("You've chosen':", chosen_date_number_of_records)

if st.button(f"Number of tickers for {chosen_date_number_of_records}"):
    st.write(select_count_no_of_record(chosen_date_number_of_records))

# --------------------------------------
# -----select_all_from_specific_date(specific_date)----
# --------------------------------------
st.write("-----------------------")
st.title("Display number of tickers for specific date")

# --------------------------------------
# -----Create CSV with tickers > $5B------
# --------------------------------------
st.write("-----------------------")
if st.button("Create csv list of tickers gt 5B"):
    st.write("In standby mode")
    # st.write(select_list_of_tickers_gt_5B())
