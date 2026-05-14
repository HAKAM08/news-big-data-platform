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
# BRONZE FILES
# =========================================

hespress_file = os.path.join(
    BASE_DIR,
    "data-lake",
    "bronze",
    "hespress",
    today,
    "articles.json"
)

cnn_file = os.path.join(
    BASE_DIR,
    "data-lake",
    "bronze",
    "cnn",
    today,
    "articles.json"
)


# =========================================
# LOAD DATASETS
# =========================================

dfs = []

# Hespress
if os.path.exists(hespress_file):

    hespress_df = pd.read_json(
        hespress_file
    )

    dfs.append(hespress_df)

    print(
        f"Hespress loaded: "
        f"{len(hespress_df)} articles"
    )

# CNN
if os.path.exists(cnn_file):

    cnn_df = pd.read_json(
        cnn_file
    )

    dfs.append(cnn_df)

    print(
        f"CNN loaded: "
        f"{len(cnn_df)} articles"
    )


# =========================================
# MERGE SOURCES
# =========================================

df = pd.concat(
    dfs,
    ignore_index=True
)

print(
    f"\nTotal merged articles: "
    f"{len(df)}"
)


# =========================================
# REMOVE DUPLICATES
# =========================================

df = df.drop_duplicates(
    subset=["id"]
)

print(
    f"After deduplication: "
    f"{len(df)}"
)


# =========================================
# REMOVE NULLS
# =========================================

df = df.dropna(
    subset=[
        "title",
        "content"
    ]
)

print(
    f"After null cleaning: "
    f"{len(df)}"
)


# =========================================
# FILTER SHORT CONTENT
# =========================================

df = df[
    df["content_length"] > 300
]

print(
    f"After content filter: "
    f"{len(df)}"
)


# =========================================
# NORMALIZE DATES
# =========================================

df["publication_date"] = pd.to_datetime(
    df["publication_date"],
    errors="coerce"
)

df["scraped_at"] = pd.to_datetime(
    df["scraped_at"],
    errors="coerce"
)


# =========================================
# CLEAN TEXT
# =========================================

df["title"] = (
    df["title"]
    .astype(str)
    .str.strip()
)

df["content"] = (
    df["content"]
    .astype(str)
    .str.strip()
)


# =========================================
# DATA QUALITY FLAGS
# =========================================

df["is_valid"] = True

df["quality_score"] = 100


# =========================================
# SILVER METADATA
# =========================================

df["silver_processed_at"] = (
    datetime.now().isoformat()
)


# =========================================
# SAVE SILVER
# =========================================

silver_dir = os.path.join(
    BASE_DIR,
    "data-lake",
    "silver",
    "unified",
    today
)

os.makedirs(
    silver_dir,
    exist_ok=True
)

silver_file = os.path.join(
    silver_dir,
    "silver_articles.parquet"
)

df.to_parquet(
    silver_file,
    index=False
)


# =========================================
# SUMMARY
# =========================================

print(
    "\n========== SILVER ETL COMPLETED =========="
)

print(f"Final Articles: {len(df)}")

print(f"Sources: {df['source'].unique()}")

print(f"Output: {silver_file}")

print(
    "==========================================\n"
)