import pandas as pd
import numpy as np

from utils.db_connection import get_db_connection


def retrieve_data(product_code=None, store_code=None, date=None, engine=None):
  def _validate_int(value, field_name):
    if value is None:
      return None
    if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
      raise ValueError(f"'{field_name}' deve ser um número inteiro.")
    return int(value)

  def _validate_iso_date(value, field_name):
    parsed = pd.to_datetime(value, format="%Y-%m-%d", errors="coerce")
    if pd.isna(parsed):
      raise ValueError(
        f"'{field_name}' deve estar no formato ano-mês-dia, exemplo: 1999-01-07"
      )
    return parsed.strftime("%Y-%m-%d")

  product_code = _validate_int(product_code, "product_code")
  store_code = _validate_int(store_code, "store_code")

  where_clauses = []
  params = {}

  if product_code is not None:
    where_clauses.append("PRODUCT_CODE = %(product_code)s")
    params["product_code"] = product_code

  if store_code is not None:
    where_clauses.append("STORE_CODE = %(store_code)s")
    params["store_code"] = store_code

  if date is not None:
    date_values = np.asarray(date, dtype=object)
    if date_values.size != 2:
      raise ValueError(
        "O campo 'date' é composto por dois valores, exemplo: [data_inicial, data_final]."
      )

    start_date = _validate_iso_date(date_values[0], "date[0]")
    end_date = _validate_iso_date(date_values[1], "date[1]")

    if start_date > end_date:
      raise ValueError("A data inicial não pode ser maior que a data final.")

    where_clauses.append("`DATE` BETWEEN %(start_date)s AND %(end_date)s")
    params["start_date"] = start_date
    params["end_date"] = end_date

  query = "SELECT * FROM data_product_sales"
  if where_clauses:
    query += " WHERE " + " AND ".join(where_clauses)

  return pd.read_sql_query(query, engine, params=params)

def run_tests(engine):
  tests = [
    ("test 1: no filters", dict()),
    ("test 2: all parameters", dict(product_code=48, store_code=1, date=["2019-01-01", "2019-01-31"])),
    ("test 3: one filter", dict(store_code=10)),
    ("test 4: no results", dict(product_code=999999, store_code=999999, date=["2019-01-01", "2019-01-31"])),
  ]

  for title, kwargs in tests:
    print(f"{title}\n")
    df = retrieve_data(engine=engine, **kwargs)
    print(df.head())
    print()

def main():
  engine = get_db_connection()
  run_tests(engine)

if __name__ == "__main__":
  main()
