import requests
from bs4 import BeautifulSoup
import os
import json
import time

BASE_URL = "https://metras.co"
HEADERS = {"User-Agent": "Mozilla/5.0"}
OUTPUT_DIR = "metras"

# Ensure output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

def scrape_article_page(url):
    """Extract full article content from the article page."""
    try:
        res = requests.get(url, headers=HEADERS)
        soup = BeautifulSoup(res.text, 'html.parser')

        content_block = soup.find("div", class_="entry-content")
        content = content_block.get_text(separator="\n").strip() if content_block else None

        return content
    except Exception as e:
        print(f"Error fetching article content from {url}: {e}")
        return None

def slugify(text):
    """Convert article title to a safe filename."""
    return "".join(c if c.isalnum() or c in ['_', '-'] else "_" for c in text).strip("_")[:100]

def save_article_json(article):
    """Save a single article as a JSON file in the output directory."""
    title_slug = slugify(article['title'] or "untitled")
    filename = os.path.join(OUTPUT_DIR, f"{title_slug}.json")
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(article, f, ensure_ascii=False, indent=2)
    print(f"💾 Saved: {filename}")

def scrape_archive_month(year, month):
    """Scrape all articles from a given year and month with pagination."""
    page = 1
    while True:
        url = f"{BASE_URL}/{year:04d}/{month:02d}/"
        if page > 1:
            url += f"page/{page}/"

        print(f"Scraping archive page: {url}")
        try:
            res = requests.get(url, headers=HEADERS)
            if res.status_code != 200:
                print(f"Page not found: {url}")
                break

            soup = BeautifulSoup(res.text, 'html.parser')
            posts = soup.find_all("article", class_="post")

            if not posts:
                print("No posts found.")
                break

            for post in posts:
                try:
                    # Title and URL
                    title_tag = post.find("h5", class_="card-title").find("a")
                    title = title_tag.get_text(strip=True) if title_tag else None
                    article_url = title_tag["href"] if title_tag else None

                    # Date
                    date_tag = post.find("small", class_="post-publish-date")
                    date = date_tag.get_text(strip=True) if date_tag else None

                    # Author
                    author_tag = post.find("a", class_="author url fn")
                    author = author_tag.get_text(strip=True) if author_tag else None

                    # Image URL
                    image_tag = post.find("div", class_="card-image").find("img")
                    image_url = image_tag["src"] if image_tag else None

                    # Category
                    category_tag = post.find("a", class_="btn-tag")
                    category = category_tag.get_text(strip=True) if category_tag else None

                    # Full content
                    content = scrape_article_page(article_url)

                    article = {
                        "title": title,
                        "author": author,
                        "date": date,
                        "category": category,
                        "url": article_url,
                        "image_url": image_url,
                        "content": content
                    }

                    save_article_json(article)
                    time.sleep(1)
                except Exception as e:
                    print(f"❌ Error processing a post: {e}")

            # Check for pagination
            next_page = soup.find("a", class_="next")
            if not next_page:
                break
            page += 1
            time.sleep(2)

        except Exception as e:
            print(f"❌ Error loading archive page: {e}")
            break

def main():
    start_year = 2018
    end_year = 2018  # Change as needed

    for year in range(start_year, end_year + 1):
        for month in range(5, 6):
            scrape_archive_month(year, month)

    print("✅ All articles saved in 'metras/' directory.")

if __name__ == "__main__":
    main()
