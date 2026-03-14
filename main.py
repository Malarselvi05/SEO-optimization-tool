# main.py

import os
from metadata_crawler import crawl_metadata
from gpt_similar_sites import get_similar_sites_from_gpt
from llm_optimizer import generate_seo_suggestions

def main(url=None, description=None):
    if url is None:
        url = input("Enter website URL: ").strip()
    if description is None:
        description = input("Enter short description: ").strip()

    api_key = os.environ.get("OPENROUTER_API_KEY", "your_api_key_here")
    config = {
        "openrouter_api_key": api_key,
        "model": "openai/gpt-4o-mini"
    }

    print("\n🔮 Asking GPT for similar sites...")
    all_sites = get_similar_sites_from_gpt(url, description, config)
    print("🧭 Sites to crawl:", all_sites)

    os.makedirs(".", exist_ok=True)

    # Crawl your site
    print(f"\n🕸️ Crawling your site: {url}")
    your_data = crawl_metadata(url, max_pages=30)
    with open("your_site_metadata.txt", "w", encoding="utf-8") as f:
        for page in your_data:
            f.write(f"URL: {page['url']}\nTitle: {page['title']}\nDescription: {page['description']}\nKeywords: {page['keywords']}\n\n")

    # Crawl competitors
    competitor_data = []
    for other_url in all_sites:
        if other_url != url:
            print(f"\n🕸️ Crawling competitor: {other_url}")
            result = crawl_metadata(other_url, max_pages=10)
            competitor_data.extend(result)

    with open("competitor_metadata.txt", "w", encoding="utf-8") as f:
        for page in competitor_data:
            f.write(f"URL: {page['url']}\nTitle: {page['title']}\nDescription: {page['description']}\nKeywords: {page['keywords']}\n\n")

    generate_seo_suggestions(config, description)

if __name__ == "__main__":
    main()
