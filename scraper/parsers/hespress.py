import requests
import hashlib
from bs4 import BeautifulSoup
from newspaper import Article
from datetime import datetime



# =========================================
# Configuration
# =========================================

BASE_URL = "https://www.hespress.com"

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
# Main Scraper Function
# =========================================

def scrape_hespress(limit=10):

    print("\n========== HESPRESS SCRAPER START ==========\n")

    articles_data = []

    try:

        # =========================================
        # Request homepage
        # =========================================

        response = requests.get(
            BASE_URL,
            headers=HEADERS,
            timeout=10
        )

        print(f"[INFO] Status Code: {response.status_code}")

        if response.status_code != 200:
            print("[ERROR] Impossible d'accéder au site.")
            return []

        # =========================================
        # Parse homepage HTML
        # =========================================

        soup = BeautifulSoup(response.text, "lxml")

        links = soup.find_all("a")

        print(f"[INFO] Nombre total de liens trouvés: {len(links)}")

        # =========================================
        # Extract article URLs
        # =========================================

        urls = set()

        for link in links:

            href = link.get("href")

            if not href:
                continue

            # Garder uniquement les vrais articles
            if (
                "hespress.com/" in href
                and href.endswith(".html")
            ):
                urls.add(href)

        print(f"[INFO] URLs d'articles trouvées: {len(urls)}")

        # =========================================
        # Scrape each article
        # =========================================

        for url in list(urls)[:limit]:

            try:

                print(f"\n[SCRAPING] {url}")

                article = Article(
                    url=url,
                    language="ar"
                )

                article.download()
                article.parse()

                # =========================================
                # Validate content
                # =========================================

                if not article.text:
                    print("[WARNING] Article vide.")
                    continue

                if len(article.text) < 100:
                    print("[WARNING] Contenu trop court.")
                    continue

                # =========================================
                # Clean content
                # =========================================

                clean_content = article.text.replace("\n", " ")

                clean_content = " ".join(
                    clean_content.split()
                )

                # =========================================
                # Build article object
                # =========================================
                article_id = hashlib.md5(
                url.encode()
                ).hexdigest()
                article_data = {
                    "id": article_id,
                    "title": article.title,
                    "author": ", ".join(article.authors),
                    "publication_date": (
                        str(article.publish_date)
                        if article.publish_date
                        else None
                    ),
                    "category": "",
                    "content": clean_content,
                    "content_length": len(clean_content),
                    "source": "Hespress",
                    "language": "ar",
                    "url": url,
                    "scraped_at": datetime.now().isoformat(),
                    "ingestion_type": "batch"
                }

                articles_data.append(article_data)

                print(f"[SUCCESS] {article.title}")

            except Exception as article_error:

                print(
                    f"[ARTICLE ERROR] {article_error}"
                )

    except Exception as global_error:

        print(f"[GLOBAL ERROR] {global_error}")

    print(
        f"\n========== TOTAL ARTICLES: "
        f"{len(articles_data)} ==========\n"
    )

    return articles_data