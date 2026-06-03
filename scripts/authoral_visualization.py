import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from sqlalchemy import text
from utils.db_connection import get_db_connection

TABLE_NAME = "IMDB_movies"
MIN_MOVIES_PER_GENRE = 20
LABEL_LIMIT = 8

def fetch_dataframe(engine, query):
    return pd.read_sql_query(text(query), engine)

def load_movies(engine):
  query = f"""
    select * from IMDB_movies"""
  return fetch_dataframe(engine, query)

def prepare_movies(df_movies):
  movies = df_movies.copy()

  numeric_columns = [
    "Year",
    "Runtime",
    "Rating",
    "Votes",
    "RevenueMillions",
    "Metascore",
  ]
  
  for column in numeric_columns:
    movies[column] = pd.to_numeric(movies[column], errors="coerce")

  movies = movies.dropna(subset=["Title", "Genre", "Rating"])
  movies["Genre"] = movies["Genre"].astype(str).str.split(",")
  return movies

def build_genre_summary(df_movies):
  exploded = df_movies.explode("Genre").copy()
  exploded["Genre"] = exploded["Genre"].astype(str).str.strip()
  exploded = exploded[exploded["Genre"].ne("")].copy()

  summary = (
    exploded.groupby("Genre", as_index=False)
    .agg(
      movie_count=("Title", "count"),
      avg_rating=("Rating", "mean"),
      median_revenue=("RevenueMillions", "median"),
      avg_votes=("Votes", "mean"),
    )
    .dropna(subset=["avg_rating", "median_revenue"])
  )

  summary = summary.loc[summary["movie_count"] >= MIN_MOVIES_PER_GENRE].copy()
  summary["bubble_size"] = np.interp(
    summary["movie_count"],
    (summary["movie_count"].min(), summary["movie_count"].max()),
    (180, 1600),
  )

  return summary.sort_values("median_revenue", ascending=False).reset_index(drop=True)


def add_quadrant_labels(ax, summary):
  top_by_revenue = summary.nlargest(LABEL_LIMIT, "median_revenue")
  top_by_rating = summary.nlargest(max(3, LABEL_LIMIT // 2), "avg_rating")
  labels = pd.concat([top_by_revenue, top_by_rating], ignore_index=True)
  labels = labels.drop_duplicates(subset=["Genre"])

  for _, row in labels.iterrows():
    ax.annotate(
      row["Genre"],
      (row["avg_rating"], row["median_revenue"]),
      xytext=(6, 5),
      textcoords="offset points",
      fontsize=9,
      color="#1f1f1f",
    )

def plot_genre_map(summary):
  sns.set_theme(style="whitegrid", context="talk")

  fig, ax = plt.subplots(figsize=(13, 8))
  ax.scatter(
    summary["avg_rating"],
    summary["median_revenue"],
    s=summary["bubble_size"],
    color="#2A6F97",
    alpha=0.78,
    edgecolor="white",
    linewidth=1.2,
  )

  rating_median = summary["avg_rating"].median()
  revenue_median = summary["median_revenue"].median()

  ax.axvline(rating_median, linestyle="--", linewidth=1.2, color="#6C757D")
  ax.axhline(revenue_median, linestyle="--", linewidth=1.2, color="#6C757D")

  add_quadrant_labels(ax, summary)

  ax.set_title(
    "Genero de filme: nota media versus receita mediana",
    fontsize=18,
    weight="bold",
    pad=18,
  )
  ax.set_xlabel("Nota media")
  ax.set_ylabel("Receita mediana (milhoes)")
  ax.text(
    0.01,
    -0.14,
    "Tamanho da bolha = numero de filmes no genero. Linhas tracejadas = medianas do dataset.",
    transform=ax.transAxes,
    fontsize=10,
    color="#555555",
  )

  best_revenue = summary.iloc[0]
  best_rating = summary.sort_values("avg_rating", ascending=False).iloc[0]
  insight = (
    f"Insight: {best_revenue['Genre']} lidera em receita mediana "
    f"({best_revenue['median_revenue']:.1f} milhoes), enquanto "
    f"{best_rating['Genre']} lidera em nota media ({best_rating['avg_rating']:.2f})."
  )
  print(insight)

  plt.tight_layout()
  return fig, ax

def main():
  engine = get_db_connection()
  df_movies = load_movies(engine)

  cleaned_movies = prepare_movies(df_movies)
  summary = build_genre_summary(cleaned_movies)
  plot_genre_map(summary)
  plt.show()

if __name__ == "__main__":
  main()

