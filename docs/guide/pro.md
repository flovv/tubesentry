# TubeSentry Pro Commercial Edition

**TubeSentry Pro** provides deep intelligence for performance marketing agencies, CMOs, and enterprise brand safety teams.

---

## Pro Features Overview

### 1. 250,000-Channel Pre-Classified Intelligence Registry
Open-core includes a bundled 2,500 seed channel database. Pro unlocks an embedded PyArrow/Parquet database containing **250,000 pre-scored YouTube channels**, enabling sub-millisecond local classification without consuming YouTube API quota.

### 2. Async 50-ID Batch YouTube Data API v3 Enricher
For unrecognized long-tail channels, Pro uses an asynchronous batch enricher to fetch metadata (topics, languages, audience tags, avatar thumbnails) in 50-ID chunks with an embedded SQLite cache.

### 3. Google Ads 65,000 Exclusion Shield
Google Ads enforces a strict hard limit of 65,000 placement exclusions at the account/MCC level. TubeSentry Pro quantizes its 250,000-channel registry to output a formatted `google_ads_65k_full_shield.csv` ready for 1-click import into Google Ads Editor.

### 4. Interactive CFO / Client HTML Pitch Deck
Compiles a standalone, single-file interactive presentation deck containing:
* Executive KPI cards (Quality index, COPPA toddler exposure, 12-month run-rate recovery).
* Chart.js interactive visualizations.
* "Wall of Shame" visual thumbnail spotlights.
* Creative Intent vs. Delivery Reality fit audit cards.

---

## Licensing & Activation

Obtain an instant license key directly via [Polar Checkout](https://buy.polar.sh/polar_cl_lRuifr3uJS0LR0k6frhg3JEKBRZNQq75hv7cS2am9cX):
* **TubeSentry Pro (Monthly):** $199/mo (unlimited unmasked audits, 250k channel registry, 65k exclusion shields, and interactive HTML pitch decks).

[![Buy TubeSentry Pro on Polar](https://img.shields.io/badge/Polar.sh-Buy%20TubeSentry%20Pro-0062FF?style=for-the-badge&logo=polar&logoColor=white)](https://buy.polar.sh/polar_cl_lRuifr3uJS0LR0k6frhg3JEKBRZNQq75hv7cS2am9cX)

```bash
# Download your platform wheel (.whl) from the Polar Customer Portal:
# https://polar.sh/spotlift/portal
tubesentry auth --key tube_-XXXX-XXXX-XXXX --wheel path/to/tubesentry_pro-*.whl
```
