# Mercado Libre Scraper API

Scrape Mercado Libre with a JSON API. This repo has working Python examples for DataGuru's Mercado Libre scraper APIs: Mercado Libre Product Details and Mercado Libre Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0062 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Mercado Libre APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Mercado Libre Product Details](#mercado-libre-product-details) | Get product details from a Mercado Libre product URL, including price and discount, installments, ratings, seller reputation, stock, specifications, variations, images and description. | $0.0062 | [https://dataguru.cc/apis/mercadolibre-product-details/](https://dataguru.cc/apis/mercadolibre-product-details/) |
| [Mercado Libre Product Search](#mercado-libre-product-search) | Search Mercado Libre by keyword in a Latin American country and get matching listings with titles, prices in local currency, discounts, installments, ratings, sellers, shipping and images. | $0.0063 | [https://dataguru.cc/apis/mercadolibre-product-search/](https://dataguru.cc/apis/mercadolibre-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/mercado-libre-scraper-api.git
cd mercado-libre-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py mercadolibre-product-details
```

## Examples

Every example covers all 2 Mercado Libre APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O mercado-libre.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Mercado Libre Product Details

Get product details from a Mercado Libre product URL, including price and discount, installments, ratings, seller reputation, stock, specifications, variations, images and description.

- Endpoint: `POST https://api.dataguru.cc/api/v1/mercadolibre/products/details`
- Price: $0.0062 per successful request ($6.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/mercadolibre-product-details/
- Documentation: https://dataguru.cc/documentation/mercadolibre-product-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Full Mercado Libre product URL from any supported country site (e.g. https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835). |

**Response fields:** `item_id`, `catalog_product_id`, `title`, `condition_and_sales`, `url`, `country`, `site`, `price`, `rating`, `review_count`, `brand`, `sku`, `gtin`, `in_stock`, `available_quantity`, `free_shipping`, `fulfillment`, `seller`, `images`, `description`, `specifications`, `variations`, `breadcrumbs`, `category_id`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/mercadolibre/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "item_id": "MLA2396564888",
  "catalog_product_id": "MLA1055308835",
  "title": "Apple iPhone 17 (256 GB) - Lavanda - Distribuidor Autorizado",
  "condition_and_sales": "Nuevo | +1000 vendidos",
  "url": "https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835",
  "country": "AR",
  "site": "mercadolibre.com.ar",
  "price": {
    "current_price": 2699999,
    "original_price": 2949999,
    "discount_percent": 8,
    "currency": "ARS",
    "installments": "Mismo precio en 12 cuotas de ARS 224,999.92"
  },
  "rating": 4.9,
  "review_count": 24791,
  "brand": "Apple",
  "sku": "MLA1055308835",
  "gtin": null,
  "in_stock": true,
  "available_quantity": "+50 disponibles",
  "free_shipping": true,
  "fulfillment": "fulfillment",
  "seller": {
    "name": "Apple",
    "id": "2386762620",
    "official_store": true,
    "reputation_level": "5_green",
    "power_seller_status": "platinum"
  },
  "images": [
    "https://http2.mlstatic.com/D_NQ_NP_951124-MLA92147446613_092025-O.webp",
    "https://http2.mlstatic.com/D_NQ_NP_804510-MLA91746481898_092025-O.webp",
    "https://http2.mlstatic.com/D_NQ_NP_686318-MLA92147271815_092025-O.webp",
    "https://http2.mlstatic.com/D_NQ_NP_806319-MLA91746472318_092025-O.webp",
    "https://http2.mlstatic.com/D_NQ_NP_893721-MLA92147233015_092025-O.webp"
  ],
  "description": "iPhone 17. Aún más sorprendente. Aún más resistente. Pantalla ProMotion de 6.3 pulgadas¹, Ceramic Shield 2, cámaras traseras de 48 MP, cámara frontal Center Stage, chip A19 y más. • AÚN MÁS SORPRENDENTE. AÚN MÁS RESISTENTE. El iPhone 17 viene en cinco espectaculares colores, con una pantalla de 6.3 pulgadas más brillante¹ y frente de Ceramic Shield 2, que es 3 veces más resistente a los rayones²…",
  "specifications": {
    "Marca": "Apple",
    "Línea": "iPhone 17",
    "Modelo": "iPhone 17",
    "Color": "Lavanda",
    "Memoria interna": "256 GB",
    "Memoria RAM": "8 GB",
    "Con ranura para tarjeta de memoria": "No",
    "Red móvil": "5G",
    "Tipo de conector de carga": "USB-C",
    "Con conector USB": "Sí",
    "Con conector jack 3.5 mm": "No",
    "Con Wi-Fi": "Sí",
    "Con GPS": "Sí",
    "Con Bluetooth": "Sí",
    "Con NFC": "Sí",
    "Con mini-HDMI": "No",
    "Resolución de la cámara trasera principal": "48 Mpx",
    "Resolución de la cámara frontal principal": "18 Mpx",
    "Características principales de las cámaras": "Foto HDR, Autoenfoque",
    "Resolución de las cámaras traseras": "24 Mpx/48 Mpx",
    "Apertura del diafragma de la cámara trasera": "f 1.6",
    "Apertura del diafragma de la cámara frontal": "f 1.9",
    "Cantidad de cámaras traseras": "2",
    "Cantidad de cámaras frontales": "1",
    "Zoom digital": "10x",
    "Con cámara": "Sí",
    "Con flash en la cámara frontal": "Sí",
    "Clasificación IP": "IP68",
    "Con teclado QWERTY físico": "No",
    "Es resistente a salpicaduras": "Sí",
    "Es resistente al agua": "Sí",
    "Es resistente al polvo": "Sí",
    "Incluye lápiz": "No",
    "Es Dual SIM": "Sí",
    "Cantidad de ranuras para tarjeta SIM": "2",
    "Tamaños de tarjeta SIM compatibles": "Nano-SIM",
    "Con eSIM": "Sí",
    "Mes de lanzamiento": "Septiembre",
    "Año de lanzamiento": "2025",
    "Nombre del sistema operativo": "iOS",
    "Versión original del sistema operativo": "26",
    "Modelo del procesador": "A19",
    "Cantidad de núcleos del procesador": "6",
    "Tamaño de la pantalla": "6,3 \"",
    "Tipo de resolución de la pantalla": "HDR",
    "Resolución de la pantalla": "2634 px x 1206 px",
    "Tecnología de la pantalla": "OLED",
    "Tipo de pantalla": "Super Retina XDR",
    "Píxeles por pulgada de la pantalla": "460 ppi",
    "Frecuencia de actualización de la pantalla": "120 Hz",
    "Con pantalla táctil": "Sí",
    "Con pantalla plegable": "No",
    "Con pantalla secundaria táctil": "No",
    "Tipo de batería": "Ion de litio",
    "Con carga rápida": "Sí",
    "Con carga inalámbrica": "Sí",
    "Con batería removible": "No",
    "Con lector de huella digital": "No",
    "Con reconocimiento facial": "Sí",
    "Con botón SOS": "Sí",
    "Peso": "177 g",
    "Altura x Ancho x Profundidad": "14.96 cm x 7.15 cm x 7.95 mm",
    "Con acelerómetro": "Sí",
    "Con sensor de proximidad": "Sí",
    "Con giroscopio": "Sí",
    "Con brújula": "Sí",
    "Con barómetro": "Sí"
  },
  "variations": [
    {
      "name": "Color",
      "selected": "Lavanda",
      "options": [
        "Azul neblina",
        "Blanco",
        "Lavanda",
        "Negro",
        "Salvia"
      ]
    },
    {
      "name": "Memoria interna",
      "selected": "256 GB",
      "options": [
        "256 GB",
        "512 GB"
      ]
    }
  ],
  "breadcrumbs": [
    "Celulares y Teléfonos",
    "Celulares y Smartphones",
    "Apple Iphone"
  ],
  "category_id": "MLA1055",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Mercado Libre Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Mercado Libre Product Search

Search Mercado Libre by keyword in a Latin American country and get matching listings with titles, prices in local currency, discounts, installments, ratings, sellers, shipping and images.

- Endpoint: `POST https://api.dataguru.cc/api/v1/mercadolibre/products/search`
- Price: $0.0063 per successful request ($6.30 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/mercadolibre-product-search/
- Documentation: https://dataguru.cc/documentation/mercadolibre-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (1-50). Default: `24`. |
| `location` | string | no | Two-letter code of the Mercado Libre country site to search (default AR). One of AR, MX, BR, CO, CL, PE, UY, EC. Allowed: `AR`, `MX`, `BR`, `CO`, `CL`, `PE`, `UY`, `EC`. |
| `query` | string | yes | Search keywords, e.g. "iphone" |

**Response fields:** `query`, `country`, `site`, `total_results`, `returned_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/mercadolibre/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "iphone"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "iphone",
  "country": "AR",
  "site": "mercadolibre.com.ar",
  "total_results": 4833,
  "returned_results": 24,
  "results": [
    {
      "item_id": "MLA1544823835",
      "product_id": "MLA1055308917",
      "title": "Apple iPhone 17 (256 GB) - Negro - Distribuidor Autorizado",
      "url": "https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-negro-distribuidor-autorizado/p/MLA1055308917",
      "price": {
        "current_price": 2599999,
        "original_price": 2999999,
        "discount_percent": 13,
        "currency": "ARS",
        "installments": "Mismo precio 6 cuotas de ARS 433,333"
      },
      "rating": 4.9,
      "seller": "Apple",
      "official_store": true,
      "image": "https://http2.mlstatic.com/D_NQ_NP_908347-MLA104127137314_012026-O.webp",
      "shipping": "Mañana | Gratis",
      "promotions": [],
      "sold_quantity": 1000,
      "category_id": "MLA1055",
      "sponsored": false
    },
    {
      "item_id": "MLA1544340915",
      "product_id": "MLA1027172667",
      "title": "Apple iPhone 15 (128 GB) - Azul - Distribuidor Autorizado",
      "url": "https://www.mercadolibre.com.ar/apple-iphone-15-128-gb-azul-distribuidor-autorizado/p/MLA1027172667",
      "price": {
        "current_price": 1849999,
        "original_price": 2289999,
        "discount_percent": 19,
        "currency": "ARS",
        "installments": "Mismo precio 12 cuotas de ARS 154,166"
      },
      "rating": 4.9,
      "seller": "Apple",
      "official_store": true,
      "image": "https://http2.mlstatic.com/D_NQ_NP_901991-MLA96144091409_102025-O.webp",
      "shipping": "Mañana | Gratis",
      "promotions": [],
      "sold_quantity": 100,
      "category_id": "MLA1055",
      "sponsored": false
    },
    {
      "item_id": "MLA2395078216",
      "product_id": "MLA1040287792",
      "title": "Apple iPhone 16 (128 GB) - Verde azulado - Distribuidor Autorizado",
      "url": "https://www.mercadolibre.com.ar/apple-iphone-16-128-gb-verde-azulado-distribuidor-autorizado/p/MLA1040287792",
      "price": {
        "current_price": 1999999,
        "original_price": 2619999,
        "discount_percent": 23,
        "currency": "ARS",
        "installments": "Mismo precio 12 cuotas de ARS 166,666"
      },
      "rating": 4.9,
      "seller": "Apple",
      "official_store": true,
      "image": "https://http2.mlstatic.com/D_NQ_NP_943980-MLA96153388743_102025-O.webp",
      "shipping": "Mañana | Gratis",
      "promotions": [],
      "sold_quantity": 50,
      "category_id": "MLA1055",
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Mercado Libre Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
