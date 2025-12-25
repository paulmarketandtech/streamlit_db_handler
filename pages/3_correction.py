from query_selectes import (
    select_OHCL_from_date_range,
    select_top100_since_april7,
    select_list_of_tickers_gt_5B,
    select_counting_pct_change_between_two_dates,
    display_csv_files,
    merge_csv_files,
    calculate_pct_change,
    select_generate_csv_pct_change_between_two_dates,
    select_top200_loosers,
    select_counting_returns_between_two_dates,
)
from datetime import date, timedelta
import streamlit as st
import pandas as pd
import numpy as np

# --------------------------------------
# -----select_OHCL_from_date_range(table, ticker, beginning_date, ending_date, field)----
# --------------------------------------
st.write("-----------------------")
st.title("Finding chosen OHCL for list of tickers in a given time range. Create CSV")

# chosen_ticker_specific_range = st.text_input(
#     "Enter ticker", key="input_specific_range_1"
# )
# if chosen_ticker_specific_range:
#     st.write("You entered:", chosen_ticker_specific_range)
# chosen_ticker_specific_range = chosen_ticker_specific_range.upper()

chosen_table_specific_range = st.selectbox(
    "Choose a table for s specific range:",
    ("stock_data", "ytd_best", "ytd_worst"),
    index=None,
    placeholder="Select a table...",
    key="table_specific_range_1",
)
st.write("You selected:", chosen_table_specific_range)

chosen_OHCL_specific_range = st.selectbox(
    "Choose from OHCL:",
    ("Open", "High", "Close", "Low"),
    index=None,
    placeholder="Select OHCL...",
    key="OHCL_specific_range_1",
)
st.write(f"You selected:", chosen_OHCL_specific_range)

chosen_beginning_date_specific_range = st.date_input(
    "Beginning date?", date.today(), key="date_specific_range_1"
)
st.write("You've chosen':", chosen_beginning_date_specific_range)

chosen_ending_date_specific_range = st.date_input(
    "Ending date?", date.today(), key="date_specific_range_2"
)
st.write("You've chosen':", chosen_ending_date_specific_range)

if st.button(
    f"Create CSV {chosen_OHCL_specific_range + 's' if chosen_OHCL_specific_range else ''}"
):
    select_OHCL_from_date_range(
        chosen_table_specific_range,
        # chosen_ticker_specific_range,
        chosen_beginning_date_specific_range,
        chosen_ending_date_specific_range,
        chosen_OHCL_specific_range,
    )


# --------------------------------------
# ----select_top100_since_april7(until_date)------
# --------------------------------------
st.write("-----------------------")
st.title("Top100 from April 7th until?")

chosen_until_date_april7 = st.date_input(
    "until date?", date.today() - timedelta(1), key="until_date_april7"
)
st.write("You've chosen':", chosen_until_date_april7)

if st.button("List Top100 since April 7"):
    st.write(select_top100_since_april7(chosen_until_date_april7))


# --------------------------------------
# ----select_counting_pct_change_between_two_dates(starting_date, ending_date)-----
# --------------------------------------
st.write("-----------------------")
st.title("Counting pct change for ALL stocks between given dates")

chosen_beginning_date_pct_change = st.date_input(
    "Beginning date?", date.today(), key="date_pct_change_start"
)
st.write("You've chosen':", chosen_beginning_date_pct_change)

chosen_starting_value_OHCL = st.selectbox(
    "Choose starting value OHCL:",
    ("open", "high", "close", "low"),
    index=None,
    placeholder="starting value OHCL:",
    key="starting_value_OHCL",
)
st.write("You selected:", chosen_starting_value_OHCL)


chosen_ending_date_pct_change = st.date_input(
    "Ending date?", date.today() - timedelta(1), key="date_pct_change_end"
)
st.write("You've chosen':", chosen_ending_date_pct_change)

chosen_ascending_or_descending = st.selectbox(
    "Ascending or Descending:",
    ("Ascending", "Descending"),
    index=None,
    placeholder="Ascending or Descending",
    key="ascending_or_descending",
)
st.write("You selected:", chosen_ascending_or_descending)

if st.button("Display pct changes"):
    st.write(
        select_counting_pct_change_between_two_dates(
            chosen_beginning_date_pct_change,
            chosen_starting_value_OHCL,
            chosen_ending_date_pct_change,
            chosen_ascending_or_descending,
        )
    )

if st.button("Generate CSV file"):
    st.write(
        select_generate_csv_pct_change_between_two_dates(
            chosen_beginning_date_pct_change, chosen_ending_date_pct_change
        )
    )

# --------------------------------------
# ----merge_csv_files()-----
# --------------------------------------
st.write("-----------------------")
st.title("Merge csv files")

csv_list = display_csv_files()

chosen_csv_first = st.selectbox(
    "Choose from avaible csv's:",
    tuple(csv_list),
    index=None,
    placeholder="Select a csv...",
    key="selet_csv_1",
)
st.write("You selected:", chosen_csv_first)

chosen_csv_second = st.selectbox(
    "Choose from avaible csv's:",
    tuple(csv_list),
    index=None,
    placeholder="Select a csv...",
    key="selet_csv_2",
)
st.write("You selected:", chosen_csv_second)

if st.button("Merge both files"):
    st.write(merge_csv_files(chosen_csv_first, chosen_csv_second))

# --------------------------------------
# ----calculate_pct_change(filename)-----
# --------------------------------------
st.write("-----------------------")
st.title("Calculate pct change in merged file")

chosen_merged_csv = st.selectbox(
    "Choose from avaible csv's:",
    tuple(csv_list),
    index=None,
    placeholder="Select a csv...",
    key="select_merged_csv",
)
st.write("You selected:", chosen_merged_csv)

if st.button("Calculate pct change in merged file"):
    st.write(calculate_pct_change(chosen_merged_csv))

# --------------------------------------
# ----topd200_loosers(filename)-----
# --------------------------------------
st.write("-----------------------")
st.title("Create csv with 200 top loosers")

chosen_top200_loosers_csv = st.selectbox(
    "Choose from avaible csv's:",
    tuple(csv_list),
    index=None,
    placeholder="Select a csv...",
    key="select_top200_loosers_csv",
)
st.write("You selected:", chosen_top200_loosers_csv)

if st.button("Create csv with 200 top loosers"):
    st.write(select_top200_loosers(chosen_top200_loosers_csv))

# --------------------------------------
# ----select_counting_returns_between_two_dates(filename)-----
# --------------------------------------
st.write("-----------------------")
st.title("Counting returns after Apr 7 and creating CSV for Top200 ")

chosen_beginning_date_returns = st.date_input(
    "Beginning date?", date(2025, 4, 7), key="date_returns_start"
)
st.write("You've chosen':", chosen_beginning_date_returns)

chosen_ending_date_returns = st.date_input(
    "Ending date?", date.today() - timedelta(1), key="date_returns_end"
)
st.write("You've chosen':", chosen_ending_date_returns)

chosen_top200_loosers_csv_returns = st.selectbox(
    "Choose from avaible csv's:",
    tuple(csv_list),
    index=None,
    placeholder="Select a csv...",
    key="select_top200_loosers_csv_returns",
)
st.write("You selected:", chosen_top200_loosers_csv_returns)

chosen_fileName_returns = st.selectbox(
    "Choose beginning of file name:",
    ("last_swing", "whole_drop"),
    index=None,
    placeholder="Select a file name...",
    key="select_fileName_returns",
)
st.write("You selected:", chosen_fileName_returns)

if st.button("Create CSV"):
    st.write(
        select_counting_returns_between_two_dates(
            chosen_beginning_date_returns,
            chosen_ending_date_returns,
            chosen_top200_loosers_csv_returns,
            chosen_fileName_returns,
        )
    )

# --------------------------------------
# ----Generating chart returns after Apr 7-----
# --------------------------------------
st.write("-----------------------")
st.title("Generating chart returns after Apr 7")

chosen_csv_generating_returns = st.selectbox(
    "Choose from avaible csv's:",
    tuple(csv_list),
    index=None,
    placeholder="Select a csv...",
    key="chosen_csv_generating_returns",
)
st.write("You selected:", chosen_csv_generating_returns)

chosen_X_axis_name = st.text_input("Enter X axis name")
if chosen_X_axis_name:
    st.write(
        "You entered:",
        chosen_X_axis_name,
        key="chosen_X_axis_name",
    )

# chosen_Y_axis_name = st.text_input("Enter ticker")
# if chosen_Y_axis_name:
#     st.write("You entered:", chosen_Y_axis_name)

if chosen_csv_generating_returns:
    df_chart = pd.read_csv(chosen_csv_generating_returns)
    if st.button("Generate Chart"):
        st.scatter_chart(
            df_chart,
            x=df_chart.columns[3],
            y=df_chart.columns[4],
            x_label=f"{chosen_X_axis_name}",
            y_label="Returns since April 7th",
        )
