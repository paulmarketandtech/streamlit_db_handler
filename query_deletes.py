from utils import conn

cur = conn.cursor()


def delete_row(table, date):
    cur.execute(f"DELETE from {table} WHERE date='{date}'")
    conn.commit()
    return "Deleted"


def delete_many_rows(table, date):
    cur.execute(f"DELETE from {table} WHERE date='{date}'")
    conn.commit()
    return "Deleted"


def delete_values_in_column_in_specific_date(tableName, column, date):
    cur.execute(f"UPDATE {tableName} SET {column} = NULL WHERE date = '{date}'")
    conn.commit()
    return "Data cleared"


tableName = "stock_data"
column = "ytd"
date = "2025-06-23"
# delete_values_in_column_in_specific_date(tableName, column, date)
