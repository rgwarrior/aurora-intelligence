# AURORA INTELLIGENCE
## Global Financial Research & Paper-Simulation Skills

A 100-skill Claude Agent Skills project for evidence-led financial-market education, historical research, data validation, chart interpretation, statistical experimentation and paper-only scenario analysis.

> **Important:** Aurora is not a trading bot, broker, investment adviser or execution system. It must not provide personalised buy/sell/hold calls, position sizing, leverage instructions, stop-loss prices or real-money trading budgets. Simulations are hypothetical and cannot guarantee future performance.

## What is included
- 100 standalone Claude skills in `skills/*/SKILL.md`
- Shared Python utilities for return calculations, data validation and reproducible simulations
- Example input data and test suite
- Integration notes for permitted, read-only data sources
- Master orchestration skill (`aurora-master-intelligence`)

## Repository structure
```text
aurora-intelligence/
├── skills/                 # 100 standalone skills
├── engine/                 # Reusable research utilities
├── documentation/          # Data and integration guidance
├── examples/               # Synthetic example datasets
├── tests/                  # Basic automated tests
├── README.md
├── LICENSE
└── requirements.txt
```

## Installation
Claude Agent Skills support varies by Claude product and environment. Follow Anthropic's current Agent Skills documentation for the supported installation location and packaging format. Copy the skill folders into the appropriate skills directory; do not assume every Claude interface loads local skills automatically.

## Data-source principles
Use official filings, central banks, statistical agencies, licensed market-data providers and permitted exchange endpoints. TradingView, Binance, CoinGecko, CoinMarketCap, Yahoo Finance, Alpha Vantage, FRED and World Bank are possible research sources, subject to their current API availability, licensing, rate limits and terms. A skill file alone does not create an API integration.

## Reproducibility
Record data source, instrument identifier, currency, units, timeframe, timezone, retrieval time, publication time, code version, parameters and random seed. Never silently mix spot and futures data, price and total-return indices, or incompatible currencies.

## 20,000-scenario simulations
A simulation count is not a measure of forecast accuracy. Use an explicit model, inspect assumptions, run sensitivity tests, compare naïve baselines, validate out-of-sample and report percentile ranges. Synthetic or simulated outputs must be labelled as such.

## Security
- Never commit API keys, passwords, cookies or exchange credentials.
- Use read-only public endpoints wherever possible.
- Never request user exchange secrets.
- No brokerage account access or order execution is implemented.

## Development
```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

## Project status
Research framework and skill specifications. Provider integrations require separate implementation, credentials where legitimately required, and compliance review.
