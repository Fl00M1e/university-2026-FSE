import json
import urllib.request

all_products = []
top_products = []
for page in range(1, 31):
    url = f"https://catalog.onliner.by/sdapi/catalog.api/search/dram?limit=30&page={page}"
    with urllib.request.urlopen(url, timeout=30) as response:
        products = json.load(response)["products"]
    if not products:
        break
    all_products += products

for product in all_products:

    if not product["prices"]:
        continue
    price = float(product["prices"]["price_min"]["amount"])
    memory_gb = float(product["description"].split()[0])
    price_per_gb = price / memory_gb

    top_products.append([
        price_per_gb,
        product["full_name"],
        price,
        product["html_url"]
    ])

top_products.sort()

for product in top_products[:10]:
    print("Название:", product[1])
    print("Цена:", product[2], "BYN")
    print("Ссылка:", product[3])
    print("Цена за 1 ГБ:", round(product[0], 2), "BYN")
    print()

