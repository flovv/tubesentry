# TubeSentry Pro Commercial Edition

**TubeSentry Pro** provides deep intelligence for performance marketing agencies, CMOs, and enterprise brand safety teams.

---

## Pro Features Overview

### 1. Top-N Spend Enrichment & Sampled Video Content Verification
In typical Google Ads placement reports, the top 300–500 channels account for 70%–85% of total spend. Pro prioritizes the **Top 500 spend channels** via 50-ID YouTube Data API v3 batch calls (only ~10 API calls) with a persistent SQLite cache, and samples recent videos via each channel's `UU...` uploads playlist (1 quota unit/channel) to score actual video titles and descriptions against your target audience.
* **Why it matters:** Moves beyond binary blocklists to verify whether Google's algorithm actually reached your ICP (**On-Target** vs. **Off-Topic / Generic** vs. **Outright Waste**).

### 2. Quality-Adjusted CPM (`qCPM`) & Curated Vendor Break-Even Math
Computes **Nominal CPM**, **Effective `qCPM`**, **On-Target `qCPM`**, and your exact **Curated Vendor Break-Even Ceiling** (the maximum all-in CPM + curation fee premium before a third-party inclusion vendor loses money on pure waste reduction), alongside **VTC/EVC Attribution Inflation** and **2026 Platform Breakpoint** checks.
* **Why it matters:** Gives CMOs objective unit-economics math to decide between reactive exclusions vs. paying 10%–15% curation vendor taxes.

### 3. Positive On-Target Inclusion Whitelists & Smart Exclusion Modes (`standalone` vs. `mcc`)
* **Positive Whitelists (`--out-inclusions`):** Exports verified `ON_TARGET` channels into a clean Google Ads Editor inclusion CSV for high-precision campaigns without vendor media taxes.
* **Standalone Mode (`--exclusion-mode standalone`):** Exports reactive-only exclusions split into **20,000-row pasteable chunks** (matching Google Ads' paste cap and protecting standalone 65,000-exclusion limits).
* **MCC Mode (`--exclusion-mode mcc`):** Supports unified shared MCC exclusion lists up to Google's **250,000-placement** limit.

### 4. Interactive CFO / Client HTML Pitch Deck
Compiles a standalone, single-file interactive presentation deck containing:
* Executive KPI cards (Quality index, COPPA toddler exposure, 12-month run-rate recovery).
* Quality-Adjusted CPM (`qCPM`) & Curated Vendor Break-Even Economics card.
* 3-Bucket Targeting Quality bar (On-Target ICP / Off-Topic Generic / Outright Waste) + Sampled Video Content Verification table.
* Chart.js visualizations and "Wall of Shame" visual thumbnail spotlights.

---

## Licensing & Activation

Obtain an instant license key directly via [Polar Checkout](https://buy.polar.sh/polar_cl_lRuifr3uJS0LR0k6frhg3JEKBRZNQq75hv7cS2am9cX):
* **TubeSentry Pro (Monthly):** $199/mo (unlimited unmasked audits, 50-ID batch YouTube API v3 enrichment, Google Ads Editor exclusion exports, and interactive HTML pitch decks).

[![Buy TubeSentry Pro on Polar](https://img.shields.io/badge/Polar.sh-Buy%20TubeSentry%20Pro-0062FF?style=for-the-badge&logo=polar&logoColor=white)](https://buy.polar.sh/polar_cl_lRuifr3uJS0LR0k6frhg3JEKBRZNQq75hv7cS2am9cX)

```bash
# Download your platform wheel (.whl) from the Polar Customer Portal:
# https://polar.sh/spotlift/portal
tubesentry auth --key tube_-XXXX-XXXX-XXXX --wheel path/to/tubesentry_pro-*.whl
```
