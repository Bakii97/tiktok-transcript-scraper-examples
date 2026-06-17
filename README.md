# TikTok Transcript Scraper — Code Examples

Ready-to-run code examples for extracting **TikTok video transcripts** (captions / subtitles) as clean JSON, in Python, Node.js and plain HTTP.

These examples call the **[TikTok Transcript Scraper on Apify](https://apify.com/aticode/tiktok-transcript-scraper)** — an API that pulls the spoken-word transcript straight from TikTok's native captions: plain text, timestamped segments, language and video metadata. No AI transcription cost, no login, no watermark tools.

> 💡 **Fair pricing:** the Actor charges only for videos that actually have a transcript. Caption-less, deleted or failed lookups are returned for free.

## Quick links

- 🎬 **Actor:** https://apify.com/aticode/tiktok-transcript-scraper
- 📖 **API reference:** https://apify.com/aticode/tiktok-transcript-scraper/api
- 🤖 **MCP / AI-agent usage:** https://apify.com/aticode/tiktok-transcript-scraper/api/mcp

## What you get per video

```json
{
  "url": "https://www.tiktok.com/@mrbeast/video/7629032018113809695",
  "videoId": "7629032018113809695",
  "author": "mrbeast",
  "durationSec": 34,
  "hasCaption": true,
  "language": "eng-US",
  "captionSource": "ASR",
  "transcript": "Drop the wrecking ball! ... Let's try wood. Drop it!",
  "segments": [{ "start": 0, "end": 2.1, "text": "Drop the wrecking ball!" }],
  "availableLanguages": ["eng-US", "vie-VN"]
}
```

## Examples

| File | Language | What it does |
|------|----------|--------------|
| [`examples/quickstart.py`](examples/quickstart.py) | Python | Single video → transcript, via the official Apify client |
| [`examples/quickstart.js`](examples/quickstart.js) | Node.js | Same, via `apify-client` |
| [`examples/raw_http.py`](examples/raw_http.py) | Python | No SDK — plain `requests` call to the run-sync endpoint |
| [`examples/bulk_transcripts.py`](examples/bulk_transcripts.py) | Python | Many URLs at once → CSV of transcripts |
| [`examples/curl_example.sh`](examples/curl_example.sh) | Shell | One-liner with `curl` |

## Setup

You need a free [Apify account](https://apify.com/) and your API token from **Settings → API & Integrations**.

```bash
export APIFY_TOKEN="apify_api_your_token_here"
```

**Python examples:**
```bash
pip install apify-client requests
python examples/quickstart.py
```

**Node.js example:**
```bash
npm install apify-client
node examples/quickstart.js
```

## Common use cases

- **Content analysis at scale** — feed TikTok transcripts into LLM / AI-agent pipelines
- **Brand & trend monitoring** — search what is actually *said* in videos, not just hashtags
- **Repurposing** — turn TikToks into blog posts, newsletters, SRT subtitles
- **Research & journalism** — quote spoken video content with timestamps

## License

MIT — see [LICENSE](LICENSE). These examples are provided as-is for use with the [TikTok Transcript Scraper](https://apify.com/aticode/tiktok-transcript-scraper).
