import os
import json
from datetime import datetime

from parsers.hespress import scrape_hespress
from parsers.cnn import scrape_cnn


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
# SCRAPING
# =========================================

print("\n========== SCRAPING START ==========\n")

hespress_articles = scrape_hespress()

cnn_articles = scrape_cnn()

print(
    f"Hespress Articles: "
    f"{len(hespress_articles)}"
)

print(
    f"CNN Articles: "
    f"{len(cnn_articles)}"
)


# =========================================
# SAVE HESPRESS
# =========================================

hespress_dir = os.path.join(
    BASE_DIR,
    "data-lake",
    "bronze",
    "hespress",
    today
)

os.makedirs(
    hespress_dir,
    exist_ok=True
)

hespress_file = os.path.join(
    hespress_dir,
    "articles.json"
)

with open(
    hespress_file,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        hespress_articles,
        f,
        ensure_ascii=False,
        indent=4
    )


# =========================================
# SAVE CNN
# =========================================

cnn_dir = os.path.join(
    BASE_DIR,
    "data-lake",
    "bronze",
    "cnn",
    today
)

os.makedirs(
    cnn_dir,
    exist_ok=True
)

cnn_file = os.path.join(
    cnn_dir,
    "articles.json"
)

with open(
    cnn_file,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        cnn_articles,
        f,
        ensure_ascii=False,
        indent=4
    )


# =========================================
# SUMMARY
# =========================================

total_articles = (
    len(hespress_articles)
    + len(cnn_articles)
)

print("\n========== SCRAPING COMPLETED ==========")

print(f"Total Articles: {total_articles}")

print(f"Hespress File: {hespress_file}")

print(f"CNN File: {cnn_file}")

print("========================================\n")