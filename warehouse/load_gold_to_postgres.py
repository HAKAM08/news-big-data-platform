import pandas as pd
from sqlalchemy import create_engine
import os
from datetime import datetime


# =========================================
# PROJECT BASE DIRECTORY
# =========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

today = datetime.now().strftime("%Y-%m-%d")


# =========================================
# POSTGRES CONNECTION
# =========================================

POSTGRES_HOST = os.getenv(
    "POSTGRES_HOST",
    "localhost"
)



POSTGRES_HOST = os.getenv(
    "POSTGRES_HOST",
    "postgres"
)

DATABASE_URL = (
    f"postgresql://admin:admin@{POSTGRES_HOST}:5432/news_dw"
)

engine = create_engine(
    DATABASE_URL
)

print(
    "\nConnected to PostgreSQL\n"
)


# =========================================
# GOLD DIRECTORY
# =========================================

gold_dir = os.path.join(
    BASE_DIR,
    "data-lake",
    "gold",
    "unified",
    today
)


# =========================================
# LOAD GOLD FILES
# =========================================

gold_summary = pd.read_parquet(

    os.path.join(
        gold_dir,
        "gold_summary.parquet"
    )
)

articles_by_source = pd.read_parquet(

    os.path.join(
        gold_dir,
        "articles_by_source.parquet"
    )
)

articles_by_language = pd.read_parquet(

    os.path.join(
        gold_dir,
        "articles_by_language.parquet"
    )
)

top_authors = pd.read_parquet(

    os.path.join(
        gold_dir,
        "top_authors.parquet"
    )
)

articles_by_date = pd.read_parquet(

    os.path.join(
        gold_dir,
        "articles_by_date.parquet"
    )
)


# =========================================
# LOAD TABLES INTO POSTGRES
# =========================================

gold_summary.to_sql(

    "gold_summary",

    engine,

    if_exists="replace",

    index=False
)

articles_by_source.to_sql(

    "articles_by_source",

    engine,

    if_exists="replace",

    index=False
)

articles_by_language.to_sql(

    "articles_by_language",

    engine,

    if_exists="replace",

    index=False
)

top_authors.to_sql(

    "top_authors",

    engine,

    if_exists="replace",

    index=False
)

articles_by_date.to_sql(

    "articles_by_date",

    engine,

    if_exists="replace",

    index=False
)


# =========================================
# SUMMARY
# =========================================

print(
    "========== POSTGRES LOAD COMPLETED =========="
)

print("Tables loaded:")

print("- gold_summary")

print("- articles_by_source")

print("- articles_by_language")

print("- top_authors")

print("- articles_by_date")

print(
    "=============================================\n"
)