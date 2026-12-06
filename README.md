# Amazon Price Tracker & BSR Sales Estimator (Streamlit + Free API)

Open-source **Streamlit** web app for tracking **Amazon US price history, 30-day Best Sellers Rank (BSR), empirical monthly unit sales estimates, 2026 FBA net payouts, high-res images, and verified AI shopping demand** — powered by [ParseShelf's free zero-auth ASIN JSON API](https://parseshelf.com/amazon-price-api/) (not affiliated with Amazon).

[![Live Amazon BSR Chart](https://parseshelf.com/best-sellers/badge/chart/B0CQVWW5QK.svg)](https://parseshelf.com/best-sellers/asin/B0CQVWW5QK/)

## Quick Start (Local)

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy Free on Streamlit Community Cloud

1. Fork this repository on GitHub.
2. Open [share.streamlit.io](https://share.streamlit.io/) → **New app** → select this repo and `app.py`.
3. Click **Deploy** — no API keys or secrets required for any tracked US Best Sellers ASIN.

## API Used

```bash
curl -s https://parseshelf.com/api/v1/public/asin-badge/B0CQVWW5QK.json | jq .
```

- **Full REST API & OpenAPI 3.1:** [parseshelf.com/docs/amazon-api/](https://parseshelf.com/docs/amazon-api/) · [`amazon-api-openapi.json`](https://parseshelf.com/amazon-api-openapi.json)
- **Free Browser Tools:** [Amazon Image Downloader](https://parseshelf.com/tools/amazon-image-downloader/) · [Sales Estimator](https://parseshelf.com/best-sellers/sales-estimator/) · [ASIN Lookup](https://parseshelf.com/free-amazon-asin-extractor/)
- **200 Daily CSV / Google Sheets Feeds:** [parseshelf.com/feed/](https://parseshelf.com/feed/)
