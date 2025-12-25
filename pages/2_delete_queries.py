import streamlit as st
from datetime import date

from query_deletes import (
    delete_row,
    delete_many_rows,
    delete_values_in_column_in_specific_date,
)

st.title("Delete Page")


# --------------------------------------
# -------delete_row(table, date)--------
# --------------------------------------
st.write("-----------------------")
st.title("Delete a single row")
chosen_table_delete_row = st.selectbox(
    "Choose a table for row delete:",
    ("market_breadth",),
    index=None,
    placeholder="Select a table...",
)
st.write("You selected:", chosen_table_delete_row)

chosen_date_delete_row = st.date_input(
    "Choose date for delete row?",
    date.today(),
    key="date2",
)
st.write("You've chosen for delete row':", chosen_date_delete_row)

if st.button("Delete specific row"):
    if chosen_table_delete_row and chosen_date_delete_row:
        st.write(delete_row(chosen_table_delete_row, chosen_date_delete_row))

# --------------------------------------
# -------delete_many_rows(table, date)--------
# --------------------------------------
st.write("-----------------------")
st.title("Delete everything for specific date")

chosen_table_delete_everrything_for_specific_date = st.selectbox(
    "Choose a table for row delete:",
    (
        "market_breadth",
        "stock_data",
        "ytd_best",
        "ytd_worst",
        "market_breadth",
        "last_correction_best",
        "last_correction_worst",
        "indexes_weekly_change",
        "commodities_weekly_change",
    ),
    index=None,
    placeholder="Select a table...",
)
st.write("You selected:", chosen_table_delete_everrything_for_specific_date)

chosen_date_delete_everrything_for_specific_date = st.date_input(
    "Choosen date for delete many rows?",
    date.today(),
    key="date_delete_many_rows",
)
st.write(
    "You've chosen for delete row':", chosen_date_delete_everrything_for_specific_date
)

if st.button("Delete everything for specific date"):
    if (
        chosen_table_delete_everrything_for_specific_date
        and chosen_date_delete_everrything_for_specific_date
    ):
        st.session_state.show_confirm = True

# Confirmation
if st.session_state.get("show_confirm", False):
    st.warning("Are you sure you want to delete this day?")
    col1, col2 = st.columns(2)
    if col1.button("Yes, delete"):
        # Perform the delete action here
        st.write(
            delete_many_rows(
                chosen_table_delete_everrything_for_specific_date,
                chosen_date_delete_everrything_for_specific_date,
            )
        )
        st.success("Item deleted.")
        st.session_state.show_confirm = False
    if col2.button("Cancel"):
        st.session_state.show_confirm = False

# --------------------------------------
# ----delete_values_in_column_in_specific_date(tableName, column, date)----
# --------------------------------------
st.write("-----------------------")
st.title("Delete values in a column in a specific date")

chosen_table_clear_values_for_specific_date = st.selectbox(
    "Choose a table to clear values from a column:",
    (
        "market_breadth",
        "stock_data",
        "ytd_best",
        "ytd_worst",
        "last_correction_best",
        "last_correction_worst",
        "indexes_weekly_change",
        "commodities_weekly_change",
    ),
    index=None,
    placeholder="Select a table...",
)
st.write("You selected:", chosen_table_clear_values_for_specific_date)

chosen_column_clear_values_for_specific_date = st.selectbox(
    "Choose a table to clear values from a column:",
    (
        "ytd",
        "previous_correction",
        "last_correction",
    ),
    index=None,
    placeholder="Select a table...",
)
st.write("You selected:", chosen_column_clear_values_for_specific_date)

chosen_date_clear_data_from_column = st.date_input(
    "Choose date for delete row?",
    date.today(),
    key="date_clear_data_from_column",
)
st.write("You've chosen for delete column:", chosen_date_clear_data_from_column)

if st.button("Delete data from a column"):
    if (
        chosen_table_clear_values_for_specific_date
        and chosen_column_clear_values_for_specific_date
        and chosen_date_clear_data_from_column
    ):
        st.write(
            delete_values_in_column_in_specific_date(
                chosen_table_clear_values_for_specific_date,
                chosen_column_clear_values_for_specific_date,
                chosen_date_clear_data_from_column,
            )
        )
