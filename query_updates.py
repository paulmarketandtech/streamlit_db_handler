import csv
from datetime import date

import pandas as pd

from utils import conn

cur = conn.cursor()


def update_stock_specific_value(table, ticker, specific_date, field, new_value):
    cur.execute(
        "UPDATE stock_data SET open = '36.64' WHERE ticker = 'ZS' AND date = '2025-05-21';"
    )
    conn.commit()


def update_split_adjusting_prices(ticker, ratio, split_date, table):
    cur.execute(
        f"UPDATE {table} SET close = close / '{ratio}' WHERE date < '{split_date}' and ticker = '{ticker}';"
    )
    cur.execute(
        f"UPDATE {table} SET open = open / '{ratio}' WHERE date < '{split_date}' and ticker = '{ticker}';"
    )
    cur.execute(
        f"UPDATE {table} SET high = high / '{ratio}' WHERE date < '{split_date}' and ticker = '{ticker}';"
    )
    cur.execute(
        f"UPDATE {table} SET low = low / '{ratio}' WHERE date < '{split_date}' and ticker = '{ticker}';"
    )
    conn.commit()


def add_column(database_name, table_name, column_name, data_type):
    connection = sqlite3.connect(database_name)
    cursor = connection.cursor()
    base_command = "ALTER TABLE '{table_name}' ADD column '{column_name}' '{data_type}'"
    sql_command = base_command.format(
        table_name=table_name, column_name=column_name, data_type=data_type
    )
    cursor.execute(sql_command)
    connection.commit()
    connection.close()


def change_column_name(database_name, table_name, column_name, new_column_name):
    connection = sqlite3.connect(database_name)
    cursor = connection.cursor()
    base_command = "ALTER TABLE '{table_name}' RENAME COLUMN '{column_name}' TO '{new_column_name}'"
    sql_command = base_command.format(
        table_name=table_name, column_name=column_name, new_column_name=new_column_name
    )
    cursor.execute(sql_command)
    connection.commit()
    connection.close()


# add_column(
#     database_name="../historical_stock_data.db",
#     table_name="stock_data",
#     column_name="march31",
#     data_type="FLOAT",
# )
# change_column_name(
#     database_name="../historical_stock_data.db",
#     table_name="stock_data",
#     column_name="march31",
#     new_column_name="last_correction",
# )
