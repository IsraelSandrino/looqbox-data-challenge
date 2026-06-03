import pandas as pd
from sqlalchemy import text

from utils.db_connection import get_db_connection


sql_third_question = """
select
	distinct(dsc.BUSINESS_NAME),
	format(sum(dps.SALES_VALUE), 2) as  TOTAL_SALES_OF_PRODUCT
from 
	data_product_sales dps 
inner join 
	data_store_cad dsc ON dsc.STORE_CODE = dps.STORE_CODE
where
	dps.`DATE` between '2019-01-01' and '2019-03-31' 
group by 
	dsc.BUSINESS_NAME
order by
	TOTAL_SALES_OF_PRODUCT desc;
"""


def fetch_dataframe(engine, query):
  return pd.read_sql_query(text(query), engine)


def main():
  engine = get_db_connection()
  dataframe = fetch_dataframe(engine, sql_third_question)
  print(dataframe)


if __name__ == "__main__":
    main()
