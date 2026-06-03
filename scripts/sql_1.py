import pandas as pd
from sqlalchemy import text

from utils.db_connection import get_db_connection


sql_first_question = """
select
	distinct(dp.PRODUCT_NAME),
	round(dp.PRODUCT_VAL, 0) as PRODUCT_VAL_FORMATED
from 
	data_product dp
order by 
	PRODUCT_VAL_FORMATED desc
limit 10;
"""

def fetch_dataframe(engine, query):
  return pd.read_sql_query(text(query), engine)
  

def main():
  engine = get_db_connection()
  dataframe = fetch_dataframe(engine, sql_first_question)
  print(dataframe)

if __name__ == "__main__":
  main()