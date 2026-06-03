import pandas as pd
from sqlalchemy import text

from utils.db_connection import get_db_connection


sql_second_question = """
select distinct
	dp.DEP_COD,
	dp.DEP_NAME
from
	data_product dp
order by
	dp.DEP_COD asc;
	
select distinct
	dp.DEP_NAME,
	dp.SECTION_NAME
from data_product dp
where dp.DEP_NAME regexp 'BEBIDA|PADARIA' 
order by dp.DEP_NAME asc;
"""

def fetch_dataframe(engine, query):
  return pd.read_sql_query(text(query), engine)
  
def main():
  engine = get_db_connection()
  dataframe = fetch_dataframe(engine, sql_second_question)
  print(dataframe)
    
if __name__ == "__main__":
  main()