import feedparser
from datetime import datetime


RSS_SOURCES = {
    "Google News - India": "https://news.google.com/rss/search?q=India+disaster+OR+flood+OR+fire+OR+landslide&hl=en-IN&gl=IN&ceid=IN:en",
    "Google News - Mumbai": "https://news.google.com/rss/search?q=Mumbai+flood+OR+fire+OR+accident&hl=en-IN&gl=IN&ceid=IN:en",
    "Google News - Cyber Crime": "https://news.google.com/rss/search?q=India+cyber+crime+OR+scam+OR+phishing&hl=en-IN&gl=IN&ceid=IN:en",
}


def fetch_source(source_name, rss_url, limit=10):
    """
    Fetch publicly available RSS intelligence.
    """

    feed = feedparser.parse(rss_url)

    articles = []

    for entry in feed.entries[:limit]:
        articles.append({
            "title": entry.get("title", "Unknown"),
            "source": source_name,
            "url": entry.get("link", ""),
            "published": entry.get(
                "published",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ),
            "summary": entry.get("summary", ""),
        })

    return articles


def collect_osint():
    """
    Collect intelligence from all configured public sources.
    """

    all_articles = []

    for source_name, rss_url in RSS_SOURCES.items():

        try:
            articles = fetch_source(source_name, rss_url)

            all_articles.extend(articles)

        except Exception as error:
            print(f"Source error: {source_name} -> {error}")

    return all_articles


if __name__ == "__main__":

    data = collect_osint()

    print(f"\nCollected {len(data)} public intelligence reports.\n")

    for article in data[:5]:

        print("────────────────────────────")
        print("TITLE:", article["title"])
        print("SOURCE:", article["source"])
        print("URL:", article["url"])