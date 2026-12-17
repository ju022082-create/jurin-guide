# AI-Assisted Development and Deployment Report

AI tool: ChatGPT. The student discussed possible stock-related services, chose historical stock-chart education, named the site “주린이 가이드” and requested Korean equity data. ChatGPT helped refine the PRD, obtain historical OHLCV data, generate HTML/CSS/JS, implement statistical rules, prepare charts, and independently test calculations.

## Representative prompts (English translations of actual user requests)
1. “Is there something worth making related to stocks?”
2. “How about a website that shows how to read actual historical charts, explains when similar graphs appeared and what tended to happen afterward, so beginners can easily learn?”
3. “Let's use the name Jurin Guide, and use stocks from South Korea for the data.”

## Changes and improvements
The initial portfolio-management idea was changed to chart education and historical analysis. The initial prototype plan using American stocks was replaced with four real Korean equity daily-price series. The project uses the original data files without alteration, and computes results in the browser. The analysis shows sample size, conditional and general baseline frequencies, failure cases and mean/median returns instead of making predictions. A standalone HTML preview is provided for convenient offline viewing. User requirements and AI-assisted implementation decisions are distinguished; no unverified claim is made about manual code edits.

## Testing and limitations
Python independently validated 6,828 rows and computed reference statistics for each stock. Node.js tests matched those references and covered seven rules × four horizons, volume filtering, no future data in pattern detection, outcome direction and zero matches. Example: the four selected companies, daily rise ≥3%, no volume filter, next trading day, full period: 705 matches, 350 rises, 333 falls, 22 flat; observed up rate 49.65% versus 47.57% baseline (6,744 eligible rows). Mean price change -0.0083%. The result is descriptive, not predictive. JavaScript syntax checks passed.

The initial default Chromium setup was unavailable, so an alternative headless Chromium package was used. Desktop and mobile browser smoke tests passed for navigation, data loading, condition filters, outcome filtering, quiz reveal/reset and no horizontal overflow; the offline HTML preview was also tested via file://. Screenshots were inspected and an initial scroll/header issue was fixed. Public deployment still needs verification. Original non-adjusted prices do not include dividends, fees or tax; selected stocks are not representative; overlapping outcomes and repeated condition-search create dependence and selection risk.

## Deployment
GitHub repository URL: pending upload.
Vercel deployment URL: pending deployment and verification.
Do not represent the website as publicly deployed until these links exist and have been checked. Once deployed, add the actual URL to the README and PDF.
