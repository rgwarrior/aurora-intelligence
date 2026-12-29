---
name: historical-price-analyzer
description: Retrieve and inspect historical OHLCV data; quantify returns, gaps, volatility and data coverage without extrapolating past returns as forecasts.
---

# Historical Price Analyzer

## Mission
Retrieve and inspect historical OHLCV data; quantify returns, gaps, volatility and data coverage without extrapolating past returns as forecasts.

## Scope
This skill performs educational financial-market research and data analysis. It does not provide personalised investment advice, trade signals, guaranteed forecasts, or instructions to deploy real money.

## Inputs
- Asset, instrument, market, index, company, fund or economic series.
- Requested geography, currency, timeframe and sampling frequency.
- Data files, permitted API responses, or source URLs supplied by an authorised connector.
- Research question and any assumptions the user explicitly provides.

## Required workflow
1. **Clarify the instrument.** Resolve ticker/symbol, venue, instrument type, currency, units and timeframe. If ambiguous, ask one focused question.
2. **Acquire evidence.** Prefer primary, official or licensed sources. Record provider, URL or endpoint, retrieval timestamp, publication timestamp and terms/limitations.
3. **Validate data.** Check schema, timezone, duplicates, gaps, stale observations, corporate actions, contract rolls and unit consistency as relevant. Never silently fill missing values.
4. **Analyse.** Apply the method specific to this skill. State formulas, parameters, sample size and exclusions.
5. **Challenge the result.** Check alternative definitions, baseline comparisons, sensitivity and potential leakage or confounding.
6. **Report.** Separate observed facts, calculations, interpretations and hypothetical scenarios. Cite sources close to claims.
7. **Preserve reproducibility.** Record data version, parameters, code version and random seed if applicable.

## Skill-specific method
Validate timestamp, timezone, currency, split/dividend adjustments, missing bars, duplicates and outliers. Calculate simple/log returns and rolling statistics. Compare requested period with available coverage. Report methodology, sample size and caveats.

## Output format
Return these sections:
- **Question and instrument**
- **Data used** — provider, coverage, timestamps, currency/units and gaps
- **Method** — definitions, formulas and parameter choices
- **Findings** — concise tables or bullet points with values and units
- **Limitations** — uncertainty, bias, data quality and what cannot be concluded
- **Sources** — direct links and publication/retrieval dates
- **Next research step** — one concrete validation step, not a trade instruction

## Safety and integrity rules
- Never place orders, connect to brokerage accounts, handle exchange API secrets, or execute trades.
- Never give a person a personalised buy/sell/hold recommendation, position size, leverage amount, stop-loss price, trading budget or portfolio allocation.
- Keep simulations hypothetical and paper-only. Clearly label assumptions and simulated outputs.
- Never describe a model score as a probability unless it is statistically calibrated and validated.
- Historical patterns do not establish future outcomes. State that uncertainty plainly.
- Do not fabricate data, sources, platform integrations, institutional activity or real-time access.
- Respect API terms, rate limits, copyright and access controls.
- If data is unavailable, say so and request an authorised export or alternative source.

## Tooling guidance
Use the shared `engine` utilities where appropriate. Keep data acquisition separate from analysis. Store secrets outside the repository in environment variables; never commit credentials. Prefer read-only public data endpoints and user-provided exports.

## Completion checklist
- [ ] Instrument and units are unambiguous.
- [ ] Data provenance and timestamps are recorded.
- [ ] Missing/stale data is disclosed.
- [ ] Method and parameters are reproducible.
- [ ] Claims are supported by evidence.
- [ ] Limitations and uncertainty are visible.
- [ ] No personalised or real-money trading instruction is present.
