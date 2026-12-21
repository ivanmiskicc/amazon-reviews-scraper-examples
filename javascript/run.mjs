// Scrapes Amazon reviews for an ASIN and prints review rows plus product summary status.
// Usage: npm install apify-client && APIFY_TOKEN=your_token node javascript/run.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('miskic/amazon-reviews-scraper').call({
    asins: ['B0F5HSNDXF'],
    maxReviews: 50,
    filterByRatings: ['critical'],
    excludeVine: true,
    productRows: true,
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
const reviews = items.filter((row) => row.rowType === 'review');
const products = items.filter((row) => row.rowType === 'product');

for (const review of reviews) {
    console.log(JSON.stringify({
        asin: review.asin,
        rating: review.rating,
        date: review.date,
        verified: review.verified,
        title: review.title,
    }));
}
console.log(`${reviews.length} reviews, product status:`, products.map((p) => `${p.asin}=${p.productStatus}`));
