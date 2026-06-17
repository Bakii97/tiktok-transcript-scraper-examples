/**
 * Quickstart: extract a TikTok transcript with the Apify Node.js client.
 *
 * Actor: https://apify.com/aticode/tiktok-transcript-scraper
 *
 * Setup:
 *   npm install apify-client
 *   export APIFY_TOKEN="apify_api_your_token_here"
 *   node examples/quickstart.js
 */
import { ApifyClient } from 'apify-client';

const ACTOR_ID = 'aticode/tiktok-transcript-scraper';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    videoUrls: [
        'https://www.tiktok.com/@mrbeast/video/7629032018113809695',
    ],
    // Optional: prefer a caption language (falls back to the spoken-language track).
    preferredLanguage: 'eng',
};

// Run the Actor and wait for it to finish.
const run = await client.actor(ACTOR_ID).call(input);

// Each dataset item is one video. You are only charged for items with hasCaption === true.
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
    if (item.hasCaption) {
        console.log(`\n@${item.author} (${item.language}):`);
        console.log(item.transcript);
    } else {
        console.log(`\nNo transcript for ${item.url} (${item.error ?? 'no captions'}) — free row.`);
    }
}
