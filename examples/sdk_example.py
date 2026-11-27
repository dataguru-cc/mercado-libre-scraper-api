"""Mercado Libre scraper API: DataGuru Python SDK example.

Runs DataGuru's Mercado Libre APIs and prints the JSON they return:
  - Mercado Libre Product Details: $0.0022 per successful request ($2.20 per 1,000)
  - Mercado Libre Product Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py mercadolibre-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def mercadolibre_product_details(dg):
    """Mercado Libre Product Details: Get product details from a Mercado Libre product URL, including price and discount, installments, ratings, seller reputation, stock, specifications, variations, images and description."""
    return dg.call(
        "mercadolibre-product-details",
        product_url="https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835",
    )


def mercadolibre_product_search(dg):
    """Mercado Libre Product Search: Search Mercado Libre by keyword in a Latin American country and get matching listings with titles, prices in local currency, discounts, installments, ratings, sellers, shipping and images."""
    return dg.call(
        "mercadolibre-product-search",
        query="iphone",
    )


EXAMPLES = {
    "mercadolibre-product-details": mercadolibre_product_details,
    "mercadolibre-product-search": mercadolibre_product_search,
}
DEFAULT = ['mercadolibre-product-details', 'mercadolibre-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
