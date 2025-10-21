import requests
from lxml import html

seed_url = "https://quotes.toscrape.com/"

r = requests.get(seed_url)

tree = html.fromstring(r.content)

urls = tree.xpath("//a/@href", smart_string=False)

print("\n".join(urls))
print(f"found {len(urls)} urls")
