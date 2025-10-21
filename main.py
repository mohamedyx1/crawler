from urllib.parse import urlparse

import requests
from lxml import html

seed_url = "https://quotes.toscrape.com/"
seed_domain = urlparse(seed_url).hostname

r = requests.get(seed_url)

tree = html.fromstring(r.content)
tree.make_links_absolute(seed_url)

urls = set(
    url
    for url in tree.xpath("//a/@href", smart_string=False)
    if urlparse(url).hostname == seed_domain
)

print("\n".join(urls))
print(f"found {len(urls)} urls")
