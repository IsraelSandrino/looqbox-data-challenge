import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from utils.db_connection import get_db_connection

QUERY_1 = """
SELECT
  STORE_CODE,
  STORE_NAME,
  START_DATE,
  END_DATE,
  BUSINESS_NAME,
  BUSINESS_CODE
FROM data_store_cad
"""

QUERY_2 = """
SELECT
  STORE_CODE,
  DATE,
  SALES_VALUE,
  SALES_QTY
FROM data_store_sales
WHERE DATE BETWEEN '2019-01-01' AND '2019-12-31'
"""

START_DATE = "2019-10-01"
END_DATE = "2019-12-31"

def fetch_dataframe(engine, query):
  return pd.read_sql_query(query, engine)

def build_recreated_table():
  engine = get_db_connection()
  stores = fetch_dataframe(engine, QUERY_1)
  sales = fetch_dataframe(engine, QUERY_2)

  sales["DATE"] = pd.to_datetime(sales["DATE"])
  sales_period = sales.loc[
    sales["DATE"].between(pd.Timestamp(START_DATE), pd.Timestamp(END_DATE))
  ].copy()

  merged = stores.merge(sales_period, on="STORE_CODE", how="inner")

  grouped = (
    merged.groupby(["STORE_CODE", "STORE_NAME", "BUSINESS_NAME"], as_index=False)
    .agg(
      total_sales_value=("SALES_VALUE", "sum"),
      total_sales_qty=("SALES_QTY", "sum"),
    )
  )

  grouped["TM"] = np.round(
    grouped["total_sales_value"] / grouped["total_sales_qty"],
    2,
  )

  grouped["Loja"] = grouped["STORE_NAME"]
  grouped["Categoria"] = grouped["BUSINESS_NAME"]

  result = grouped.loc[:, ["Loja", "Categoria", "TM"]].copy()
  result["Loja"] = pd.Categorical(result["Loja"], ordered=True)
  result = result.sort_values(by="Loja", kind="stable")
  result["Loja"] = result["Loja"].astype(str)

  return result.reset_index(drop=True)

def plot_table(df):
  sns.set_theme(style="whitegrid", context="notebook")

  display_df = df.copy()
  display_df["TM"] = display_df["TM"].map(lambda value: f"{value:.2f}")

  fig, ax = plt.subplots(figsize=(11, 7))
  ax.axis("off")

  table = ax.table(
    cellText=display_df.values,
    colLabels=display_df.columns,
    cellLoc="center",
    loc="center",
  )
  table.auto_set_font_size(False)
  table.set_fontsize(11)
  table.scale(1, 1.4)

  header_color = sns.color_palette("Blues", 6)[4]
  alt_row_color = sns.color_palette("Blues", 6)[0]
  
  for (row, col), cell in table.get_celld().items():
    cell.set_edgecolor("white")
    
    if row == 0:
      cell.set_facecolor(header_color)
      cell.get_text().set_color("white")
      cell.get_text().set_weight("bold")
    elif row % 2 == 0:
      cell.set_facecolor(alt_row_color)

  plt.tight_layout()
  return fig, ax

def main():
  result = build_recreated_table()
  plot_table(result)
  plt.show()

if __name__ == "__main__":
  main()