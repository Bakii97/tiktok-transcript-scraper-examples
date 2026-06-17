#!/bin/bash
# Extract a TikTok transcript with a single curl call.
#
# Actor: https://apify.com/aticode/tiktok-transcript-scraper
#
# Setup:
#   export APIFY_TOKEN="apify_api_your_token_here"
#   bash examples/curl_example.sh

curl -s -X POST \
  "https://api.apify.com/v2/acts/aticode~tiktok-transcript-scraper/run-sync-get-dataset-items?token=${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
        "videoUrls": ["https://www.tiktok.com/@mrbeast/video/7629032018113809695"],
        "preferredLanguage": "eng"
      }'
