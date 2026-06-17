"""
Bulk: extract transcripts for many TikTok videos at once and write them to CSV.

Actor: https://apify.com/aticode/tiktok-transcript-scraper

Setup:
    pip install apify-client
    export APIFY_TOKEN="apify_api_your_token_here"
    python examples/bulk_transcripts.py
"""
import csv
import os

from apify_client import ApifyClient

ACTOR_ID = "aticode/tiktok-transcript-scraper"

# Put as many TikTok URLs here as you like — standard links and vm./vt. short links work.
VIDEO_URLS = [
    "https://www.tiktok.com/@mrbeast/video/7629032018113809695",
    "https://www.tiktok.com/@theanh28entertainment/video/7640319697522642184",
]


def main() -> None:
    client = ApifyClient(os.environ["APIFY_TOKEN"])

    run = client.actor(ACTOR_ID).call(run_input={"videoUrls": VIDEO_URLS})

    rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    with open("transcripts.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["videoId", "author", "language", "hasCaption", "transcript"])
        for item in rows:
            writer.writerow([
                item.get("videoId"),
                item.get("author"),
                item.get("language"),
                item.get("hasCaption"),
                item.get("transcript") or "",
            ])

    found = sum(1 for r in rows if r.get("hasCaption"))
    print(f"Wrote {len(rows)} rows to transcripts.csv — {found} with a transcript (only those were billed).")


if __name__ == "__main__":
    main()
