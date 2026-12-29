# Data-source and integration policy

## Provider checklist
Before implementing a connector, verify the provider's current:
- API documentation and endpoint stability
- licensing and redistribution terms
- authentication requirements
- rate limits and retention rules
- timestamp conventions, units and adjustment methodology

## Candidate research sources
- TradingView: charting and user-authorised exports; do not scrape or bypass controls.
- Binance: public market endpoints for supported symbols; no account or order endpoints.
- CoinGecko and CoinMarketCap: crypto market metadata and prices, subject to plan limits.
- Yahoo Finance and Alpha Vantage: equity/ETF historical data, subject to current access terms.
- FRED and World Bank: macroeconomic series and metadata.
- Company filings, exchanges and central banks: primary disclosures and policy releases.

## Minimum provenance record
`provider`, `source_url`, `instrument_id`, `market`, `currency`, `unit`, `timeframe`, `timezone`, `retrieved_at_utc`, `published_at_utc`, `adjustment_method`, `license_note`.

Do not call a dataset real-time unless the provider confirms its update cadence and the retrieved timestamp demonstrates freshness.
