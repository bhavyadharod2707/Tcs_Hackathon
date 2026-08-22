# Product Requirements Document (PRD)
## AI Pulse — Automated Student Newsletter Generator

**Event:** TCS Tech Day @ D J Sanghvi College of Engineering
**Track:** P7 — AI for Education + Knowledge Sharing
**Doc owner:** Hackathon Team
**Status:** Draft v1.0

---

## 1. Overview

AI Pulse is an AI-powered application that collects recent AI/tech updates from a curated list of approved sources, filters and ranks them for relevance to students and aspiring software engineers, and automatically generates a short, digestible newsletter — personalized to each user's field of interest.

Unlike a generic one-size-fits-all newsletter, AI Pulse starts by asking the user what field/domain they care about (e.g., Web Dev, ML/AI, Cybersecurity, Cloud/DevOps, Data Science, Product/Design) and tailors the content pipeline and final newsletter to that preference.

---

## 2. Problem Statement

College clubs need to keep students informed about important AI/tech developments that affect their skills, tools, career, and learning — but manually finding, verifying, and summarizing relevant updates from many sources is time-consuming. Students also don't want long, generic articles; they want short, relevant, easy-to-scan updates in their specific area of interest.

---

## 3. Goals & Non-Goals

### Goals (Prototype Scope)
- Collect approved AI/tech updates from a predefined list of sources.
- Let the user select a **field of interest** at the start (this is our key differentiator).
- Filter, dedupe, and rank content by relevance to the selected field + general student/SWE relevance.
- Summarize each item in plain language with a "Why it matters" note.
- Generate a compact, well-formatted newsletter (weekly or monthly).
- Allow a club coordinator to review, edit, approve, or remove items before publishing.
- Working end-to-end demo with sample/cached data (no dependency on live feeds for the demo).

### Non-Goals (Out of Scope for Hackathon)
- Real-time/continuous crawling infrastructure.
- Multi-language support.
- User accounts, auth, or long-term personalization/ML-based learning of preferences.
- Mobile app (web demo is sufficient).
- Scraping unverified social media or personal student data.

---

## 4. Target Users

| User | Need |
|---|---|
| **Student (Reader)** | Wants quick, relevant AI/tech updates in their field without reading long articles |
| **Club Coordinator (Editor)** | Wants to review AI-curated content before it goes out, and control quality/tone |

---

## 5. User Flow

### 5.1 Student / Reader Flow
1. User lands on the app.
2. **Onboarding step:** User selects their field of interest from a list (e.g., AI/ML, Web Development, Cybersecurity, Data Science, Cloud/DevOps, General Tech) — single or multi-select.
3. Optionally selects newsletter frequency: Weekly / Monthly.
4. System generates/fetches a newsletter filtered and ranked for that field.
5. User views the newsletter: headline, 3–5 key updates, each with plain-language summary, "why it matters," topic tag, reading-time indicator, and source link.
6. User can regenerate for a different field, or subscribe (mock/demo subscribe for hackathon) to receive future editions.

### 5.2 Club Coordinator / Editor Flow
1. Coordinator opens the review dashboard.
2. Sees AI-collected and AI-ranked items grouped by field/topic.
3. Can edit summary text, remove irrelevant items, approve items.
4. Clicks "Publish" → newsletter is generated/finalized for that field and frequency.

---

## 6. Core Features

### 6.1 Field Preference Selector (Key Differentiator)
- Presented at app start, before any newsletter is shown.
- Options: AI/ML, Web Dev, Cybersecurity, Data Science, Cloud/DevOps, Product/Design, General Tech (extendable list).
- Drives filtering/ranking logic downstream — this preference is the primary relevance signal alongside general student/SWE relevance.

### 6.2 Content Collection
- Pulls from a predefined list of approved sources: public websites, RSS feeds, tech blogs, research summaries, product announcement pages, learning portals.
- Captures for each item: source title, publication date, link, topic, short extract (where permitted).
- For the hackathon prototype: use sample/cached content (a local JSON dataset simulating scraped articles) so the demo doesn't depend on live internet access or rate limits.

### 6.3 Deduplication & Filtering
- Remove duplicate/near-duplicate stories (e.g., same story covered by multiple sources).
- Filter by relevance to (a) the user's selected field, and (b) general "useful to students/future software engineers" criteria.

### 6.4 Relevance Ranking
- Score/rank items using a combination of:
  - Keyword/topic match to selected field.
  - Recency.
  - Source type weighting (e.g., official product announcement > general blog).
- AI-based ranking prompt (LLM call) can assign a relevance score + one-line justification per item.

### 6.5 Summarization & "Why It Matters"
- For each selected item, generate:
  - A plain-language 2–3 sentence summary.
  - A "Why it matters" note tailored to students/future engineers in the selected field.
  - Topic category tag.
  - Estimated reading time for the original article.
- Never reproduce full article text — only original summaries with attribution and a link.

### 6.6 Newsletter Generation
- Auto-generates a compact newsletter with:
  - Headline.
  - 3–5 key updates (per field).
  - Plain-language summaries + "why it matters."
  - Source attribution + link for further reading.
  - Topic categories and reading-time indicators.
  - Weekly or Monthly format toggle.
- Rendered as Inshorts-style scannable cards (see 6.7) rather than a formal text block.

### 6.7 Inshorts-Style Card Format (Consumption Layer)
The newsletter *structure* stays as required by the brief (headline + curated updates + attribution), but each item is **presented as a scannable card**, not a paragraph block — so it reads like Inshorts, not a formal bulletin.

- **1-line bold headline** per update (Inshorts-style, not a full sentence summary).
- **2–3 line plain-language body** — hard cap, no paragraph walls.
- **"Why it matters"** as one punchy line, not a formal explanation.
- Topic tag + reading-time badge shown as small chips on the card.
- **Frontend UI:** vertical swipe/scroll card stack (one update per screen/card) instead of a long static page — gives the "reels" feel while remaining a newsletter under the hood.
- "Read full article" link on each card for anyone who wants the source.
- Design rationale to include in the pitch: *this satisfies the brief's own requirement of plain language + concise + no overwhelming long articles, while matching how students actually consume content on mobile.*

### 6.8 Coordinator Review & Edit Step
- Simple dashboard/table view listing AI-curated items.
- Actions: Edit summary text, Remove item, Approve.
- "Publish" action finalizes the newsletter output — generates both the card-stack view and a plain scrollable page as a fallback.

---

## 7. Data Considerations

- Only use content from the predefined/approved source list.
- Store: source title, publication date, link, topic, short extract.
- Use sample/cached content for the prototype demo (live scraping optional/stretch).
- Every item must be clearly attributed to its source.
- Do not copy full articles — summaries only.
- Do not use unverified social media content or any personal student data.

---

## 8. Example (from problem brief)

> The application finds updates about an AI coding assistant, a new open-source model, and an industry report on software engineering roles. It ranks the items for student relevance and creates a one-page newsletter with short summaries, a "Why it matters" note, useful links, and a quick learning challenge.

**Extension for our version:** if the user selected "AI/ML" as their field, all three items above would rank highly; if a user selected "Cybersecurity," the system would prioritize different cached items (e.g., a CVE disclosure, a security tool update) instead.

---

## 9. Proposed Tech Stack (Hackathon-Friendly)

| Layer | Suggestion |
|---|---|
| Frontend | Simple HTML/CSS/JS (or React if time allows) — field selector onboarding screen + Inshorts-style swipeable card newsletter view + coordinator dashboard |
| Backend | **Python — Flask or FastAPI** (serves API routes, calls LLM, returns JSON to frontend) |
| Content Source (Prototype) | Python list of dicts for mock articles (10–20 sample entries across fields), optionally dumped to a `.json` file via `json.dump`; optional live RSS fetch (`feedparser` library) as stretch goal |
| AI Layer | `anthropic` Python SDK — used for relevance scoring, summarization, "why it matters" generation, newsletter copy generation |
| Storage | In-memory Python list/dict for the hackathon demo; `.json` file for persistence if needed; SQLite (via `sqlite3`) as a stretch goal |
| Dedup | Simple Python similarity check (keyword/title overlap using `difflib.SequenceMatcher`, or embeddings as a stretch goal) |

---

## 10. Success Metrics (for Demo/Judging)

- End-to-end flow works: field selection → filtered newsletter generated → coordinator can edit/approve → publish.
- Newsletter is genuinely different in content when a different field is selected (proves personalization works).
- Summaries are original (not copy-pasted), attributed, and concise.
- Demo runs reliably without needing live internet (cached data fallback works).

---

## 11. Prototype Build Priorities (in order)

1. Mock content dataset (10–20 articles tagged by field/topic).
2. Field preference selector UI (onboarding screen).
3. Filtering + ranking logic tied to selected field.
4. LLM-powered summarization + "why it matters" generation.
5. Newsletter render view (headline, items, attribution, reading time).
6. Coordinator review/edit/approve/publish dashboard.
7. Stretch: live RSS fetch for 1–2 real sources; weekly/monthly toggle; learning challenge generator.

---

## 12. Risks & Mitigations

| Risk | Mitigation |
|---|---|
| Live source fetching fails/rate-limited during demo | Use cached/sample dataset as primary demo path |
| LLM hallucinates facts not in source | Prompt constrains model to only summarize provided extract text, never invent details |
| Judges ask about scale to real deployment | Have a short answer ready: swap mock feed for real RSS ingestion + scheduled job, same pipeline downstream |
