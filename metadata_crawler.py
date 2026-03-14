import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque
import time

HEADERS = {"User-Agent": "Mozilla/5.0"}

def is_valid(url):
    return not url.lower().endswith(('.jpg', '.png', '.pdf', '.css', '.js', '.svg', '.ico'))

def crawl_metadata(start_url, max_pages=30):
    visited = set()
    queue = deque([start_url])
    results = []

    while queue and len(visited) < max_pages:
        url = queue.popleft()
        if url in visited:
            continue
        visited.add(url)
        try:
            res = requests.get(url, headers=HEADERS, timeout=20)
            soup = BeautifulSoup(res.text, "html.parser")
            title = soup.title.string.strip() if soup.title else ""
            desc = soup.find("meta", attrs={"name": "description"})
            keywords = soup.find("meta", attrs={"name": "keywords"})
            results.append({
                "url": url,
                "title": title,
                "description": desc["content"] if desc and desc.get("content") else "",
                "keywords": keywords["content"] if keywords and keywords.get("content") else ""
            })
            for a in soup.find_all("a", href=True):
                new_url = urljoin(url, a["href"])
                if urlparse(new_url).netloc == urlparse(start_url).netloc and is_valid(new_url):
                    queue.append(new_url)
            time.sleep(1)
        except Exception as e:
            print(f"❌ Error on {url}: {e}")
    return results
