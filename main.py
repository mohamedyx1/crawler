from urllib.parse import urlparse

import requests
from lxml import html

seed_url = "https://quotes.toscrape.com/"
seed_domain = urlparse(seed_url).hostname

to_crawl = {seed_url}
crawled = set()

while to_crawl:
    url = to_crawl.pop()
    print(f"crawling: {url}")

    r = requests.get(url)

    tree = html.fromstring(r.content)
    tree.make_links_absolute(seed_url)

    extracted = set(
        url
        for url in tree.xpath("//a/@href", smart_string=False)
        if urlparse(url).hostname == seed_domain
    )

    crawled.add(url)
    extracted -= crawled
    to_crawl |= extracted

# print("\n".join(urls))
print(f"found {len(crawled)} urls")
