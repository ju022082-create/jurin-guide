# Jurin Guide (주린이 가이드) | Product Requirements Document
Data Literacy Foundations · Assignment 4 · Joo Si-eon (20260870) · December 17, 2026

## 1. Product overview
Jurin Guide is a Korean-language, chart-learning web service that helps beginner investors understand technical chart terminology with actual Korean equity OHLCV data. Rather than offer buy/sell signals or promise returns, it teaches how to formulate a reproducible chart condition, measure subsequent historical outcomes and recognize uncertainty.

## 2. Target users
Korean-speaking students and novice investors who have seen candlestick charts but do not know how to read them. They need plain explanations, examples from familiar Korean companies and a way to test claims about a pattern without mistaking an observed association for a prediction.

## 3. Project goals
- Deliver at least three navigable sections: Learn, Historical analysis, Practice, and Data.
- Explain candle bodies/wicks, trading volume, moving averages and seven reproducible conditions through visual examples.
- Let users choose a company (or all four), period, chart condition, volume filter and forward horizon, and calculate historical up/down/flat frequencies, average/median return and same-universe baseline.
- Show matching historical candlesticks, including successful and unsuccessful outcomes; hide the next trading day in a quiz until the user answers.
- Use real Korean equities and transparent data coverage; run as a static website with no backend, then deploy from a GitHub repository through Vercel.

## 4. Core user scenario
A beginner opens Learn, selects a large upward day, then chooses Samsung Electronics and a 3% threshold. They compare the observed next-day rise frequency with the baseline, browse a real chart and see a case where the price subsequently fell. They then practice on a hidden historical next day and learn that the chart pattern does not guarantee a direction.

## 5. Feature list and priorities
Must-have: candle fundamentals, reproducible pattern definitions, interactive historical condition explorer, counts and baseline, real case charts, practice with reveal, clear navigation, data provenance/limitations and Vercel deployment. Should-have: four-stock selector, adjustable daily-change/volume thresholds, 1/3/5/10-day horizons, period filter, responsive layout and source links. Nice-to-have: broader representative stock universe, additional patterns, chronological out-of-sample validation and data refresh.

## 6. Page structure
Learn: chart basics and seven pattern cards. Analysis: selected filters, statistics, baseline comparison, case charts and case list. Practice: incomplete real historical chart, prediction question and disclosed outcome. Data: source attribution, period, formula, data checks and limitations.

## 7. Technical requirements
HTML5, CSS3, vanilla JavaScript, Canvas 2D; four original historical JSON snapshots from 한국주식데이터 (aikstockdata.com), underlying source Financial Services Commission public data portal (KRX confirmed daily prices); Python QA script and Node.js tests. Use close-to-close price change (non-adjusted, no dividends/fees) as outcome. Evaluate only information available by the signal day's close; exclude incomplete lookback/future windows; compare conditions and baseline on the same eligible universe. Static deployment without external APIs or backend; preserve dataset source and non-commercial conditions.

## 8. Design requirements
A friendly Korean-language educational interface with clean light background, deep navy typography, consistent spacing, Korean-market red/blue candles, accessible text alternatives for charts and a responsive layout. Clearly distinguish historical results from predictions. A minimum sample warning and source attribution remain visible.

## 9. Milestones
1. Define requirements and assess Korean daily data.
2. Prototype learning sections and load snapshots.
3. Implement historical conditions, chart, quiz and responsive UI.
4. Independently verify calculations and test UI locally.
5. Publish via GitHub/Vercel and record the verified deployment URL.
