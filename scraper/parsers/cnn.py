import requests
from bs4 import BeautifulSoup
from newspaper import Article
from datetime import datetime
import hashlib


# =========================================
# CONFIGURATION
# =========================================

BASE_URL = "https://edition.cnn.com"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 "
        "(Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 "
        "(KHTML, like Gecko) "
        "Chrome/122.0 Safari/537.36"
    )
}


# =========================================
# CNN SCRAPER
# =========================================

def scrape_cnn(limit=10):

    print("\n========== CNN SCRAPER START ==========\n")

    articles_data = []

    try:

        response = requests.get(
            BASE_URL,
            headers=HEADERS,
            timeout=10
        )

        print(
            f"[INFO] Status Code: "
            f"{response.status_code}"
        )

        soup = BeautifulSoup(
            response.text,
            "lxml"
        )

        links = soup.find_all("a")

        urls = set()

        # =========================================
        # EXTRACT CNN ARTICLE URLS
        # =========================================

        for link in links:

            href = link.get("href")

            if not href:
                continue

            # Relative URL
            if href.startswith("/"):

                href = BASE_URL + href

            # Filter CNN articles
            if (
                "cnn.com" in href
                and "/2026/" in href
            ):

                urls.add(href)

        print(
            f"[INFO] URLs trouvées: "
            f"{len(urls)}"
        )

        # =========================================
        # SCRAPE ARTICLES
        # =========================================

        for url in list(urls)[:limit]:

            try:

                print(f"\n[SCRAPING] {url}")

                article = Article(url)

                article.download()

                article.parse()

                # Skip empty
                if not article.text:
                    continue

                # Skip short
                if len(article.text) < 300:
                    continue

                # =========================================
                # CLEAN CONTENT
                # =========================================

                clean_content = (
                    article.text
                    .replace("\n", " ")
                )

                clean_content = " ".join(
                    clean_content.split()
                )

                # =========================================
                # UNIQUE ARTICLE ID
                # =========================================

                article_id = hashlib.md5(
                    url.encode()
                ).hexdigest()

                # =========================================
                # ARTICLE OBJECT
                # =========================================

                article_data = {

                    "id": article_id,

                    "title": article.title,

                    "author": (
                        ", ".join(article.authors)
                        if article.authors
                        else "Unknown"
                    ),

                    "publication_date": (
                        str(article.publish_date)
                        if article.publish_date
                        else None
                    ),

                    "category": "news",

                    "content": clean_content,

                    "content_length": len(
                        clean_content
                    ),

                    "source": "CNN",

                    "language": "en",

                    "url": url,

                    "scraped_at": (
                        datetime.now().isoformat()
                    ),

                    "ingestion_type": "batch"
                }

                articles_data.append(
                    article_data
                )

                print(
                    f"[SUCCESS] "
                    f"{article.title}"
                )

            except Exception as article_error:

                print(
                    f"[ARTICLE ERROR] "
                    f"{article_error}"
                )

    except Exception as global_error:

        print(
            f"[GLOBAL ERROR] "
            f"{global_error}"
        )

    print(
        f"\n========== TOTAL CNN ARTICLES: "
        f"{len(articles_data)} ==========\n"
    )

    return articles_data