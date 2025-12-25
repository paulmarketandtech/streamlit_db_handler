import csv
from datetime import date

import pandas as pd

from utils import conn

cur = conn.cursor()


def select_stock_specific_value(table, ticker, specific_date, field):
    res = cur.execute(
        f"SELECT {field} FROM '{table}' WHERE date='{specific_date}' AND ticker='{ticker}'"
    )
    query_result = res.fetchone()
    return query_result[0]


def select_count_no_of_record(specific_date):
    res = cur.execute(
        f"SELECT COUNT(*) AS all_tickers FROM stock_data WHERE date = '{specific_date}';"
    )
    query_result = res.fetchall()
    return query_result[0][0]


# select_count_no_of_record("2025-01-02")


def select_list_of_tickers_gt_5B():
    table = "list_of_tickers_lt_5B"
    res = cur.execute(f"SELECT ticker FROM {table};")
    result = res.fetchall()
    list_of_tickers = []
    for ticker in result:
        list_of_tickers.append(ticker[0])

    # with open("5B_tickers.csv", "w", newline="", encoding="utf-8") as f:
    #     writer = csv.writer(f)

    #     for item in list_of_tickers:
    #         writer.writerow([item])

    return list_of_tickers


def select_list_of_tickers_gt_10B():
    table = "list_of_tickers_lt_2B"
    res = cur.execute(f"SELECT ticker FROM {table} WHERE market_cap > '10000000000';")
    result = res.fetchall()
    list_of_tickers = []
    for ticker in result:
        list_of_tickers.append(ticker[0])

    return list_of_tickers


list_of_tickers = select_list_of_tickers_gt_5B()
list_of_tickers_10B = select_list_of_tickers_gt_10B()


def select_OHCL_from_date_range(table, beginning_date, ending_date, field):
    """
    It takes OHCL from a user.
    For example High and it searches for the highes values for all stocks in a given date range
    """
    df = pd.DataFrame(columns=["ticker", field])

    for ticker in list_of_tickers_10B:
        try:
            res = cur.execute(
                f"SELECT ticker, date, {field} FROM {table} WHERE ticker = '{ticker}' and date BETWEEN '{beginning_date}' AND '{ending_date}';"
            )
            result = res.fetchall()
            symbol, date, price = zip(*result)
            df.loc[len(df)] = (
                ticker,
                f"{max(price) if field == 'High' else min(price)}",
            )
            df.to_csv(f"{field}_{str(ending_date).replace('-', '')}.csv", index=False)
        except ValueError as e:
            print(f"{ticker}: {e}")
    return result


def select_top100_since_april7(until_date):
    query_top100 = cur.execute(
        f"SELECT date, ticker, last_correction FROM stock_data WHERE date = '{until_date}'"
    )
    result = query_top100.fetchall()
    df = pd.DataFrame(
        result,
        columns=["Date", "Ticker", "April7"],
    )
    df_last_correction_sorted = df.sort_values(by="April7", ascending=False)
    df_top100 = df_last_correction_sorted.head(100)
    return df_top100


# Wydzielić generowanie DF i zrobić osobne func do wyświetlania i csv. potem zrobić z tego klasę
# query_start_date zmienić open na OHCL
def select_counting_pct_change_between_two_dates(
    starting_date, starting_OHCL, ending_date, ordering
):
    # df = pd.DataFrame(
    #     columns=["ticker", "starting_value", "ending_value", "pct_change"]
    # )
    df = pd.DataFrame(columns=["ticker", "pct_change"])

    for ticker in list_of_tickers:
        try:
            query_start_date = cur.execute(
                f"SELECT {starting_OHCL} FROM stock_data WHERE date = '{starting_date}' and ticker = '{ticker}'"
            )
            result_opening_price_start_date = query_start_date.fetchone()[0]

            query_ending_date = cur.execute(
                f"SELECT close FROM stock_data WHERE date = '{ending_date}' and ticker = '{ticker}'"
            )
            result_closing_price_end_date = query_ending_date.fetchone()[0]

            pct_change = (
                (result_closing_price_end_date - result_opening_price_start_date)
                / result_opening_price_start_date
                * 100
            )

            # df.loc[len(df)] = (
            #     ticker,
            #     result_opening_price_start_date,
            #     result_closing_price_end_date,
            #     round(pct_change, 2),
            # )
            df.loc[len(df)] = (
                ticker,
                round(pct_change, 2),
            )
        except TypeError as e:
            print(f"{ticker}: {e}")

    df_sorted = df.sort_values(
        by="pct_change", ascending=False if ordering == "Ascending" else True
    )
    return df_sorted


def select_counting_returns_between_two_dates(
    starting_date, ending_date, csv_input_filename, csv_output_filename
):
    df_returns = pd.DataFrame(columns=["ticker", "returns"])
    df = pd.read_csv(csv_input_filename)
    tickers = list(df["ticker"])

    for ticker in tickers:
        try:
            query_start_date = cur.execute(
                f"SELECT open FROM stock_data WHERE date = '{starting_date}' and ticker = '{ticker}'"
            )
            result_opening_price_start_date = query_start_date.fetchone()[0]

            query_ending_date = cur.execute(
                f"SELECT close FROM stock_data WHERE date = '{ending_date}' and ticker = '{ticker}'"
            )
            result_closing_price_end_date = query_ending_date.fetchone()[0]

            pct_change = (
                (result_closing_price_end_date - result_opening_price_start_date)
                / result_opening_price_start_date
                * 100
            )

            df_returns.loc[len(df_returns)] = (
                ticker,
                pct_change,
            )
        except TypeError as e:
            print(f"{ticker}: {e}")

    format_ending_date = str(ending_date).replace("-", "")
    df[f"returns_{format_ending_date}"] = df_returns["returns"]
    df.to_csv(f"{csv_output_filename}_{format_ending_date}.csv", index=False)

    return df_returns.head()


def select_generate_csv_pct_change_between_two_dates(starting_date, ending_date):
    df = select_counting_pct_change_between_two_dates(starting_date, ending_date)
    df = df[["ticker", "starting_value", "ending_value", "pct_change"]]
    output_file = f"returns_{starting_date}_{ending_date}.csv"
    df.to_csv(output_file, index=False)


def select_all_from_specific_date(specific_date):
    query_specific_date = cur.execute(
        f"SELECT date, ticker, open, high, close, low FROM stock_data WHERE date = '{specific_date}' AND ticker LIKE 'VG%'"
    )
    result = query_specific_date.fetchall()
    print(result)


specific_date = date(2024, 11, 5)
# select_all_from_specific_date(specific_date)


def merge_csv_files(first_file, second_file):
    df_first_file = pd.read_csv(first_file)
    df_second_file = pd.read_csv(second_file)
    result = pd.merge(df_first_file, df_second_file, on="ticker", how="outer")
    result = result.dropna()
    output_file = f"{first_file.split('_')[0]}_{second_file.split('_')[0]}_{first_file.split('_')[1].split('.')[0]}_{second_file.split('_')[1].split('.')[0]}.csv"
    result.to_csv(output_file, index=False)


def display_csv_files():
    result = []
    for x in os.listdir():
        if x.endswith(".csv"):
            result.append(x)
    return result


def calculate_pct_change(filename):
    df = pd.read_csv(filename)
    df["pct_change"] = (df[df.columns[2]] - df[df.columns[1]]) / df[df.columns[1]] * 100
    df_sorted = df.sort_values(by="pct_change", ascending=True)
    df_sorted.to_csv(filename, index=False)


# calculate_pct_change("High_Low_20250228_20250410.csv")


def select_top200_loosers(filename):
    df = pd.read_csv(filename)
    df.head(200).to_csv(f"top200_{filename}", index=False)


# TODO:
"""
previous correction - to be remove? extra check?
merge, deploy
corrections
select_all_from_specific_date(specific_date)
"""

specific_date = date(2025, 4, 29)
beginning_date = date(2025, 4, 30)
ending_date = date(2025, 5, 21)
split_date = date(2025, 6, 8)
ticker = "ORLY"
field = "close"
table = "stock_data"
ratio = 15
new_value = "3"
# select_stock_specific_value(table, ticker, specific_date, field)
# select_OHCL_from_date_range(table, ticker, beginning_date, ending_date, field)
# update_stock_specific_value(table, ticker, specific_date, field, new_value)
# update_split_adjusting_prices(ticker, ratio, split_date, table)
