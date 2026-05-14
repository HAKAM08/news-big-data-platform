import pandas as pd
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
# LOAD SILVER DATA
# =========================================

silver_file = os.path.join(
    BASE_DIR,
    "data-lake",
    "silver",
    "unified",
    today,
    "silver_articles.parquet"
)

print(
    f"\nLoading Silver dataset:\n"
    f"{silver_file}\n"
)

df = pd.read_parquet(
    silver_file
)

print(
    f"Loaded Articles: {len(df)}"
)


# =========================================
# GLOBAL KPIs
# =========================================

total_articles = len(df)

avg_content_length = round(
    df["content_length"].mean(),
    2
)

total_sources = df["source"].nunique()

total_languages = df["language"].nunique()


# =========================================
# ARTICLES BY SOURCE
# =========================================

articles_by_source = (

    df.groupby("source")

    .size()

    .reset_index(
        name="article_count"
    )

    .sort_values(
        by="article_count",
        ascending=False
    )
)


# =========================================
# ARTICLES BY LANGUAGE
# =========================================

articles_by_language = (

    df.groupby("language")

    .size()

    .reset_index(
        name="article_count"
    )

    .sort_values(
        by="article_count",
        ascending=False
    )
)


# =========================================
# TOP AUTHORS
# =========================================

top_authors = (

    df.groupby("author")

    .size()

    .reset_index(
        name="article_count"
    )

    .sort_values(
        by="article_count",
        ascending=False
    )
)


# =========================================
# ARTICLES BY DATE
# =========================================

articles_by_date = (

    df.groupby(
        df["scraped_at"].dt.date
    )

    .size()

    .reset_index(
        name="article_count"
    )

)

articles_by_date.columns = [
    "date",
    "article_count"
]


# =========================================
# GOLD SUMMARY
# =========================================

gold_summary = pd.DataFrame([

    {

        "total_articles":
            total_articles,

        "average_content_length":
            avg_content_length,

        "total_sources":
            total_sources,

        "total_languages":
            total_languages,

        "gold_generated_at":
            datetime.now().isoformat()
    }

])


# =========================================
# CREATE GOLD DIRECTORY
# =========================================

gold_dir = os.path.join(
    BASE_DIR,
    "data-lake",
    "gold",
    "unified",
    today
)

os.makedirs(
    gold_dir,
    exist_ok=True
)


# =========================================
# SAVE GOLD DATASETS
# =========================================

gold_summary.to_parquet(

    os.path.join(
        gold_dir,
        "gold_summary.parquet"
    ),

    index=False
)

articles_by_source.to_parquet(

    os.path.join(
        gold_dir,
        "articles_by_source.parquet"
    ),

    index=False
)

articles_by_language.to_parquet(

    os.path.join(
        gold_dir,
        "articles_by_language.parquet"
    ),

    index=False
)

top_authors.to_parquet(

    os.path.join(
        gold_dir,
        "top_authors.parquet"
    ),

    index=False
)

articles_by_date.to_parquet(

    os.path.join(
        gold_dir,
        "articles_by_date.parquet"
    ),

    index=False
)


# =========================================
# SUMMARY
# =========================================

print(
    "\n========== GOLD LAYER COMPLETED =========="
)

print(f"Total Articles: {total_articles}")

print(f"Total Sources: {total_sources}")

print(f"Total Languages: {total_languages}")

print(f"\nGold datasets saved in:\n{gold_dir}")

print(
    "==========================================\n"
)