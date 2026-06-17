"""
No SDK: extract a TikTok transcript with a plain HTTP call.

Uses the Apify "run-sync-get-dataset-items" endpoint, which runs the Actor
and returns the dataset items in a single request.

Actor: https://apify.com/aticode/tiktok-transcript-scraper

Setup:
    pip install requests
    export APIFY_TOKEN="apify_api_your_token_here"
    python examples/raw_http.py
"""
import os

import requests

ACTOR_ID = "aticode~tiktok-transcript-scraper"  # tilde form for the REST API
ENDPOINT = f"https://api.apify.com/v2/acts/{ACTOR_ID}/run-sync-get-dataset-items"


def main() -> None:
    token = os.environ["APIFY_TOKEN"]
    payload = {
        "videoUrls": [
            "https://www.tiktok.com/@mrbeast/video/7629032018113809695",
        ],
        "preferredLanguage": "eng",
    }

    response = requests.post(ENDPOINT, params={"token": token}, json=payload, timeout=120)
    response.raise_for_status()

    for item in response.json():
        if item.get("hasCaption"):
            print(f"\n@{item['author']} ({item['language']}):")
            print(item["transcript"])
        else:
            print(f"\nNo transcript for {item['url']} — free row.")


if __name__ == "__main__":
    main()
