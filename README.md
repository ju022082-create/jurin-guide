# 주린이 가이드 | Jurin Guide

A Korean-language educational static website for exploring actual historical stock charts, comparing conditional outcomes with a baseline, and practicing chart interpretation. This is a Data Literacy Foundations assignment (2026-12-17), not live investment advice or a prediction service.

## Main features
- Learn candlesticks, volume, moving averages and seven rule-based patterns.
- Analyze Samsung Electronics (005930), SK hynix (000660), NAVER (035420), Hyundai Motor (005380) individually or together; set rule, threshold, volume multiplier, period and horizon.
- Compare up/down/flat frequencies, sample size, mean/median price changes and baseline; browse real matching candles and filter outcomes.
- Practice with actual historical candles and reveal the next observed day after answering.
- Read methodology, sources and limitations; download original historical JSONs.

## Local run
No build or package installation required. From the project directory:

```bash
python -m http.server 8000
```

Open http://localhost:8000 in a browser. Do not double-click the HTML file because browsers may block fetching local data.

## Test
```bash
python scripts/validate_data.py
node tests/analysis.test.js
```
The Python script checks each original dataset and independently computes reference statistics. Node checks matching counts, directions, statistics, volume filter, seven rules with four horizons, and no future data in pattern detection.

## Data
Data: 한국주식데이터 (aikstockdata.com) — underlying source: Financial Services Commission public data portal (KRX confirmed daily prices). Snapshot date: 2026-12-15. Four original JSON files (1,707 records each, 6,828 total), 2020-01-02 to 2026-12-15. [Dataset documentation](https://aikstockdata.com/downloads/history). Original snapshots retained unchanged under `data/`; the original data license is included in each file. Educational, non-commercial use only; attribution required, source KOGL Type 4 conditions apply. Prices are unadjusted, not real-time; returns are close-to-close price changes, not total returns. Four hand-picked stocks do not represent the market. Historical frequencies and overlapping observations are not forecasts.

## Vercel deployment
1. Create a new GitHub repository and upload contents of this folder, including `data/`.
2. In Vercel choose Add New → Project → import the repository. Select Other / static site, root directory `./`; leave build and output settings at defaults (no build command).
3. Deploy and verify the public URL opens and loads all sections.

Deployment URL: **Not deployed yet — replace this line with the verified Vercel URL after deployment.**

## Project structure
- `index.html`, `style.css`, `app.js`: user interface and chart rendering
- `analysis.js`: deterministic stock conditions, statistics, and OHLCV normalization
- `data/`: original historical data snapshots
- `scripts/validate_data.py`, `tests/`: reference calculation and automated tests
- `PRD.md`: product requirements written before implementation

### Optional offline preview
Run `python scripts/build_preview.py` to generate a self-contained HTML file one folder above the project; it can be opened directly without a local web server. Use the original project folder for GitHub/Vercel deployment.

Optional browser smoke test: with a local HTTP server at port 8765, run `python tests/browser_smoke.py` (requires Python Playwright and a Chromium installation). Set `JURIN_CHROMIUM` to an alternative browser executable if needed. Desktop/mobile navigation, data loading, conditional results, case filters, quiz and responsive overflow were tested locally. Public deployment remains to be verified.
