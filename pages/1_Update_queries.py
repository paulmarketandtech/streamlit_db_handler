from datetime import date

import streamlit as st

from query_updates import update_split_adjusting_prices, update_stock_specific_value

st.title("Update Page")

# --------------------------------------
# -----update_split_adjusting_prices(ticker, ratio, split_date, table)----
# --------------------------------------
st.title("Update split adjusting prices")

chosen_ticker_split = st.text_input("Enter ticker")
if chosen_ticker_split:
    st.write("You entered:", chosen_ticker_split)
chosen_ticker_split = chosen_ticker_split.upper()

split_ratio = st.text_input(
    "Split ratio:\nEnter number > 1 if split or < 1 if reverse split"
)
if split_ratio:
    st.write("You entered:", split_ratio)

split_date = st.date_input("Split date?", date.today(), key="split_date")
st.write("You've chosen':", split_date)

split_table = st.selectbox(
    "Choose a table:",
    ("stock_data", "ytd_best", "ytd_worst"),
    index=None,
    placeholder="Select a table...",
)
st.write("You selected:", split_table)

if st.button("Update prices after split"):
    if chosen_ticker_split and split_ratio and split_date and split_table:
        st.write(
            update_split_adjusting_prices(
                chosen_ticker_split, split_ratio, split_date, split_table
            )
        )
