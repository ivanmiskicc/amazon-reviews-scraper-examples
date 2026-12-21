# Amazon Reviews Scraper API: Python, JavaScript, n8n and MCP examples

Extract reviews and product details from amazon.com by product URL or ASIN: star rating, title, body text, date,
country, verified purchase flag, variant, Amazon Vine flag, helpful votes and full product metadata on every row. No
Amazon API key, no login, no proxies to manage.

These examples call [Amazon Reviews Scraper API](https://apify.com/miskic/amazon-reviews-scraper) on Apify, which costs
**$0.45 per 1,000 reviews** on Starter (vs $5.00 on the market leader) and **$0.00045 per product checked**. The free
Apify plan is enough to run every example below.

## What you get

One row per review (`rowType: "review"`), plus an optional summary row per ASIN (`rowType: "product"` when
`productRows: true`):

| Field | Example |
|---|---|
| `asin` / `productUrl` | `B0F5HSNDXF` / `https://www.amazon.com/dp/B0F5HSNDXF` |
| `rating` | `1` |
| `title` / `text` | `"It didn't last long."` / full review text |
| `date` / `country` | `"2026-12-09"` / `"United States"` |
| `verified` / `vine` | `true` / `false` |
| `variant` / `helpfulVotes` | `"Black, 100W"` / `12` |
| `reviewId` / `reviewUrl` / `reviewKey` | Amazon review ID, direct link and stable dedup hash |
| `productTitle` / `productBrand` | Product title and brand repeated on every row |
| `productRating` / `productReviewsTotal` | `4.3` / `964` |
| `productPrice` / `productAvailability` | `"$25.98"` / `"In Stock"` |
| `productStatus` / `reviewsReturned` | On `rowType: "product"` rows: `reviewsFound`, `noReviews`, `failed` or `notReached` |

Real sample rows (reviews + product summary row) are in [sample-output.json](sample-output.json).

## Quick start

1. Create a free account at [apify.com](https://apify.com) and copy your API token from **Settings → API & Integrations**.
2. Pick an example:
   - [Python](python/run.py): scrapes critical reviews (1–3 stars), excludes Amazon Vine samples and saves `reviews.csv`.
   - [JavaScript](javascript/run.mjs): prints reviews and product summary status as JSON.
   - [n8n](n8n/workflow.json): tracks critical non-Vine complaints in Google Sheets. Import with **Workflows → Import from file**.

### Python

```bash
pip install "apify-client>=3"
APIFY_TOKEN=your_token python python/run.py
```

### JavaScript

```bash
npm install apify-client
APIFY_TOKEN=your_token node javascript/run.mjs
```

### Any language, one HTTP call

```bash
curl -X POST "https://api.apify.com/v2/acts/miskic~amazon-reviews-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "asins": ["B0F5HSNDXF"],
    "maxReviews": 50,
    "filterByRatings": ["critical"],
    "excludeVine": true,
    "productRows": true
  }'
```

### AI agents (MCP)

Connect Claude, Cursor, Windsurf or any MCP client directly to this Actor:

```text
https://mcp.apify.com?tools=miskic/amazon-reviews-scraper
```

## Input

| Field | What it does | Example |
|---|---|---|
| `productUrls` | Amazon product links (`/dp/`, `/gp/product/`, `/product-reviews/`) | `[{"url": "https://www.amazon.com/dp/B0F5HSNDXF"}]` |
| `asins` | 10-character Amazon ASINs (can be used instead of or alongside `productUrls`) | `["B0F5HSNDXF"]` |
| `maxReviews` | Max reviews per product (1–100) | `100` |
| `filterByRatings` | `allStars`, `fiveStar`..`oneStar`, `positive` (4–5), `critical` (1–3) | `["critical"]` |
| `reviewsCutoffDate` | Date (`YYYY-MM-DD`) or relative window (`30 days`, `6 months`) — included in base price | `"30 days"` |
| `reviewsFilterByKeywords` | Keep only reviews whose title or body mentions any of these words | `["battery", "broke"]` |
| `variantFilter` | Keep only reviews for specific size/color/style variants | `["Black", "100W"]` |
| `verifiedOnly` | Keep only Amazon Verified Purchase reviews | `true` |
| `excludeVine` | Drop Amazon Vine free-sample reviews for clean organic sentiment | `true` |
| `productRows` | Emit one `rowType: "product"` summary row per ASIN (`reviewsFound`/`noReviews`/`failed`) | `true` |
| `onlyNewReviews` | Return only reviews not seen in earlier runs with the same `monitorName` | `true` |
| `monitorName` | State key for `onlyNewReviews` monitoring | `"my-brand"` |

*Note: Keyword-to-reviews search (`searchQueries`, $0.045/search add-on) activates automatically on January 4, 2027.*

## Use cases

- **Competitor weakness research:** pull `critical` (1–3 star) reviews across top ASINs to find recurring defects before launching a product.
- **Organic sentiment without Vine noise:** set `excludeVine: true` and `verifiedOnly: true` before feeding reviews into an LLM.
- **Variant quality checks:** use `variantFilter` to isolate complaints for a single color, size or pack count.
- **Daily brand monitoring:** schedule daily runs with `onlyNewReviews: true` so every alert triggers only on brand-new reviews.

## FAQ

**Can I migrate from `junglee/amazon-reviews-scraper` without changing my input?** Yes — `productUrls`, `maxReviews`,
`filterByRatings`, `reviewsCutoffDate` and `reviewsFilterByKeywords` work as drop-in replacements, and date filtering
is included at $0.45/1K instead of an extra paid add-on. See the
[migration guide](https://ivanmiskicc.github.io/switch-from-junglee-amazon-reviews.html).

**Why does `productRows: true` matter in pipelines?** When an ASIN has zero matching reviews (or fails to load),
`productRows: true` still writes a `rowType: "product"` record with `productStatus` and `reviewsReturned`, so your ETL
job knows every ASIN was processed.

**How many reviews per product?** Up to 100 per ASIN on amazon.com. `productReviewsTotal` on every row shows the total
review count on Amazon.

## Links

- [Amazon Reviews Scraper API on Apify](https://apify.com/miskic/amazon-reviews-scraper)
- [Migration guide from Junglee Amazon Reviews Scraper](https://ivanmiskicc.github.io/switch-from-junglee-amazon-reviews.html)
- [Google Maps Scraper examples](https://github.com/ivanmiskicc/google-maps-scraper-examples)
- [Instagram Scraper examples](https://github.com/ivanmiskicc/instagram-scraper-examples)
- [Reddit Scraper examples](https://github.com/ivanmiskicc/reddit-scraper-examples)
- [All scrapers & docs](https://ivanmiskicc.github.io)

MIT licensed examples. Questions: open an issue.
