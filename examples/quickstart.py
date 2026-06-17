"""
Quickstart: extract a TikTok transcript with the Apify Python client.

Actor: https://apify.com/aticode/tiktok-transcript-scraper

Setup:
    pip install apify-client
    export APIFY_TOKEN="apify_api_your_token_here"
    python examples/quickstart.py
"""
import os

from apify_client import ApifyClient

ACTOR_ID = "aticode/tiktok-transcript-scraper"


def main() -> None:
    token = os.environ["APIFY_TOKEN"]
    client = ApifyClient(token)

    run_input = {
        "videoUrls": [
            "https://www.tiktok.com/@mrbeast/video/7629032018113809695",
        ],
        # Optional: prefer a caption language (falls back to the spoken-language track).
        "preferredLanguage": "eng",
    }

    # Runs the Actor and waits for it to finish.
    run = client.actor(ACTOR_ID).call(run_input=run_input)

    # Each dataset item is one video. You are only charged for items with hasCaption == true.
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        if item.get("hasCaption"):
            print(f"\n@{item['author']} ({item['language']}):")
            print(item["transcript"])
        else:
            print(f"\nNo transcript for {item['url']} ({item.get('error', 'no captions')}) — free row.")


if __name__ == "__main__":
    main()
