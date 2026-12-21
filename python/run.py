# Scrapes critical non-Vine Amazon reviews for an ASIN and saves them to reviews.csv.
# Usage: pip install "apify-client>=3" && APIFY_TOKEN=your_token python python/run.py
import csv
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("miskic/amazon-reviews-scraper").call(run_input={
    "asins": ["B0F5HSNDXF"],
    "maxReviews": 50,
    "filterByRatings": ["critical"],
    "excludeVine": True,
    "verifiedOnly": True,
    "productRows": True,
})

items = list(client.dataset(run.default_dataset_id).iterate_items())
reviews = [row for row in items if row.get("rowType") == "review"]
products = [row for row in items if row.get("rowType") == "product"]

fields = [
    "asin", "rating", "title", "text", "date", "country",
    "verified", "variant", "helpfulVotes", "vine",
    "productTitle", "productRating", "productPrice", "productUrl",
]
with open("reviews.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(reviews)

print(f"Saved {len(reviews)} reviews to reviews.csv ({len(products)} product summary rows)")
