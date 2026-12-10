import re
from urllib.parse import urlparse


def parse_products(text):
    """Разделяет список товаров на отдельные названия."""

    return [
        product.strip()
        for product in re.split(r"[,;\n]+", text)
        if product.strip()
    ]


def extract_product_link(links):
    """Выбирает первую подходящую ссылку на товар ВкусВилл."""

    unique_links = {}

    for item in links:
        url = item["url"].split("?")[0]
        title = item["title"].strip()

        parsed_url = urlparse(url)

        if (
            title
            and parsed_url.hostname
            and parsed_url.hostname.endswith("vkusvill.ru")
            and "/goods/" in parsed_url.path
            and url not in unique_links
        ):
            unique_links[url] = title

    if unique_links:
        return next(iter(unique_links))

    return None