import requests
import pandas as pd
import xml.etree.ElementTree as ET
from tqdm import tqdm
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# Try multiple sitemap entry points
SITEMAP_URLS = [
    "https://www.shl.com/sitemap.xml",
    "https://www.shl.com/sitemap_index.xml",
    "https://www.shl.com/sitemap-products.xml"
]


def fetch_url(url, retries=3, timeout=15):
    for attempt in range(retries):
        try:
            resp = requests.get(url, headers=HEADERS, timeout=timeout)
            if resp.status_code == 200:
                return resp.text
        except requests.exceptions.RequestException:
            time.sleep(3)
    return None


def parse_sitemap(xml_text):
    root = ET.fromstring(xml_text.encode("utf-8"))
    return [loc.text for loc in root.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]


def get_all_sitemaps():
    for sitemap_url in SITEMAP_URLS:
        print(f"Trying sitemap: {sitemap_url}")
        xml_text = fetch_url(sitemap_url)
        if xml_text:
            try:
                sitemaps = parse_sitemap(xml_text)
                print(f"Loaded {len(sitemaps)} sitemap entries")
                return sitemaps
            except ET.ParseError:
                continue
    raise RuntimeError("Unable to load any sitemap endpoint")


def get_product_urls(sitemap_urls):
    product_urls = set()

    for sm in sitemap_urls:
        xml_text = fetch_url(sm)
        if not xml_text:
            continue

        try:
            urls = parse_sitemap(xml_text)
            for url in urls:
                if "/products/" in url and "job" not in url.lower():
                    product_urls.add(url)
        except ET.ParseError:
            continue

    return product_urls


def scrape_product(url):
    try:
        r = requests.get(url, headers=HEADERS, timeout=10)
        if r.status_code != 200:
            return None

        text = r.text.lower()
        name = url.split("/")[-2].replace("-", " ").title()

        test_type = "Mixed"
        if "personality" in text:
            test_type = "P"
        elif "skill" in text or "knowledge" in text:
            test_type = "K"

        return {
            "name": name,
            "url": url,
            "description": r.text[:3000],
            "test_type": test_type
        }
    except requests.exceptions.RequestException:
        return None


def main():
    print("Fetching sitemap index...")
    sitemap_urls = get_all_sitemaps()

    print("Fetching product URLs...")
    product_urls = get_product_urls(sitemap_urls)
    print(f"Total product URLs found: {len(product_urls)}")

    records = []
    for url in tqdm(product_urls):
        data = scrape_product(url)
        if data:
            records.append(data)

    df = pd.DataFrame(records).drop_duplicates(subset="url")
    df.to_csv("data/shl_assessments.csv", index=False)

    print(f"Final Individual Test Solutions count: {len(df)}")


if __name__ == "__main__":
    main()
