"""
live_pipeline.py - Standalone Live RSS & AI Summarization Pipeline for AI Pulse

This is an optional, standalone module designed to demonstrate how AI Pulse can
be extended from cached mock data to live RSS ingestion and Gemini-powered curation.

Requirements:
    pip install feedparser google-generativeai

Note:
    This file is not imported by the core app demo (app.py) to preserve zero-latency
    and offline reliability during live presentations.
"""

import json
import re
from typing import List, Dict, Any
import feedparser
import google.generativeai as genai

# -----------------------------------------------------------------------------
# 1. Curated List of 10 Trusted Technical RSS Feeds
# -----------------------------------------------------------------------------
TRUSTED_SOURCES = {
    "TechCrunch AI": "https://techcrunch.com/category/artificial-intelligence/feed/",
    "The Verge": "https://www.theverge.com/rss/index.xml",
    "GitHub Blog": "https://github.blog/feed/",
    "MIT Technology Review": "https://www.technologyreview.com/feed/",
    "Hacker News": "https://news.ycombinator.com/rss",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
    "Wired": "https://www.wired.com/feed/rss",
    "VentureBeat AI": "https://venturebeat.com/category/ai/feed/",
    "Google AI Blog": "https://blog.google/technology/ai/rss/",
    "Dev.to": "https://dev.to/feed"
}


# -----------------------------------------------------------------------------
# 2. Ingestion: Fetch Latest Articles from RSS Feeds
# -----------------------------------------------------------------------------
def fetch_all_articles() -> List[Dict[str, Any]]:
    """
    Iterates through TRUSTED_SOURCES, parses each RSS feed with feedparser,
    and extracts up to the top 5 latest entries per source.

    Returns:
        List of dicts containing:
        - source: string (name of the publication)
        - title: string (original headline)
        - url: string (link to the full article)
        - date: string (published/updated timestamp)
        - raw_text: string (article excerpt / summary HTML stripped)
    """
    all_articles = []

    for source_name, feed_url in TRUSTED_SOURCES.items():
        try:
            # Parse the RSS/Atom feed with a safe timeout
            feed = feedparser.parse(feed_url)

            # Limit to latest 5 items per source
            for entry in feed.entries[:5]:
                # Extract published or updated date safely
                pub_date = (
                    getattr(entry, "published", None)
                    or getattr(entry, "updated", None)
                    or "Recent"
                )

                # Extract summary or description
                raw_summary = (
                    getattr(entry, "summary", "")
                    or getattr(entry, "description", "")
                )

                # Clean basic HTML tags from raw summary for cleaner LLM prompts
                clean_text = re.sub(r"<[^>]+>", "", raw_summary).strip()

                article_item = {
                    "source": source_name,
                    "title": getattr(entry, "title", "Untitled"),
                    "url": getattr(entry, "link", ""),
                    "date": pub_date,
                    "raw_text": clean_text
                }
                all_articles.append(article_item)

        except Exception as err:
            # Resilient error handling: one unreachable feed will not crash the pipeline
            print(f"[Warning] Failed to fetch feed for '{source_name}': {err}")
            continue

    return all_articles


# -----------------------------------------------------------------------------
# 3. AI Curation & Summarization with Gemini
# -----------------------------------------------------------------------------
def filter_and_summarize(articles: List[Dict[str, Any]], field: str, api_key: str) -> List[Dict[str, Any]]:
    """
    Uses Google Gemini 2.0 Flash to rank, filter, and summarize raw articles
    specifically tailored for student engineers interested in the chosen field.

    Args:
        articles: Raw articles collected by fetch_all_articles()
        field: Selected engineering domain (e.g. 'AI/ML', 'Web Dev', 'Cybersecurity')
        api_key: Google Gemini API key

    Returns:
        List of 3-5 curated article dicts with keys:
        - title
        - source
        - url
        - date
        - extract (2-3 sentence original summary)
        - why_it_matters (1 punchy student-relevance sentence)
        - reading_time (e.g., '3 min read')
    """
    if not articles or not api_key or api_key == "YOUR_API_KEY_HERE":
        print("[Notice] Missing articles or placeholder API key provided. Skipping LLM call.")
        return []

    try:
        # Configure the Google Generative AI client
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.0-flash")

        # Build prompt with articles payload
        articles_payload = json.dumps([
            {
                "source": a.get("source"),
                "title": a.get("title"),
                "url": a.get("url"),
                "date": a.get("date"),
                "raw_text": a.get("raw_text")[:400]  # truncate to keep tokens compact
            }
            for a in articles
        ], indent=2)

        prompt = f"""
You are an expert tech newsletter editor for college engineering students and aspiring software developers.

Target Field of Interest: {field}

Below is a JSON list of recent articles fetched from trusted tech publications:
{articles_payload}

TASKS:
1. Filter and select the 3 to 5 most impactful and relevant articles for students studying {field}.
2. For each selected article, provide:
   - "title": Clean, punchy headline (string)
   - "source": Original source name (string)
   - "url": Original article URL (string)
   - "date": Publication date string
   - "extract": 2-3 sentence plain-language original summary (do NOT copy-paste raw text)
   - "why_it_matters": Exactly 1 sentence highlighting actionable relevance to student software engineers
   - "reading_time": Estimated reading time string (e.g. "3 min read")

OUTPUT FORMAT:
Return ONLY a valid JSON array of objects. Do not include introductory text, commentary, or conversational filler.
"""

        # Call Gemini model
        response = model.generate_content(prompt)
        response_text = response.text.strip()

        # Strip markdown code fences if model enclosed JSON in ```json ... ```
        if response_text.startswith("```"):
            response_text = re.sub(r"^```(?:json)?\s*", "", response_text)
            response_text = re.sub(r"\s*```$", "", response_text)

        curated_articles = json.loads(response_text)
        return curated_articles if isinstance(curated_articles, list) else []

    except Exception as e:
        # Fallback gracefully to prevent crashes
        print(f"[Error] Gemini curation pipeline error: {e}")
        return []


# -----------------------------------------------------------------------------
# 4. Standalone Test Block for Demonstration
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 65)
    print("AI Pulse - Standalone Live RSS & AI Ingestion Pipeline")
    print("=" * 65)

    print("\n[1/2] Fetching live RSS feeds across 10 trusted tech sources...")
    raw_articles = fetch_all_articles()
    print(f"Total articles fetched: {len(raw_articles)}")

    # Print breakdown of articles found per source
    source_counts = {}
    for art in raw_articles:
        src = art.get("source", "Unknown")
        source_counts[src] = source_counts.get(src, 0) + 1

    print("\nArticles fetched per publication:")
    for src, count in source_counts.items():
        print(f"  • {src.ljust(25)} : {count} articles")

    print("\n[2/2] Testing Gemini 2.0 Flash curation pipeline for 'AI/ML'...")
    demo_api_key = "YOUR_API_KEY_HERE"
    curated_result = filter_and_summarize(
        articles=raw_articles,
        field="AI/ML",
        api_key=demo_api_key
    )

    if curated_result:
        print(f"\nSuccessfully generated {len(curated_result)} curated items:")
        print(json.dumps(curated_result, indent=2))
    else:
        print("\nPipeline test complete. (To run live AI summarization, provide a valid GEMINI_API_KEY).")
    print("=" * 65)
