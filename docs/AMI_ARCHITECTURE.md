# AMI architecture (design; mostly not built)

Five layers. Information flows downward only through evidence and risk controls; no layer may bypass them. Status of each module: see the [skills catalogue](AMI_SKILLS_CATALOGUE.md). Nothing here authorises execution.

| Layer | Responsibility | Today |
|---|---|---|
| 1 Market data and evidence | Bars, timeframes, bid/ask where available, quality, timestamps, provenance, freshness, append-only evidence ledger | Partly built in `bot-contest` (ledger, freshness gate). Spread history does not exist: one bid/ask snapshot only |
| 2 Market intelligence | Scanner, event/context, market state, volatility, cross-market and timeframe relationships | Early analysis functions only. Scanner and events NOT STARTED |
| 3 Analysis and scenario engine | Historical comparison, regime analysis, hypothesis tests, uncertainty, baselines, out-of-sample evaluation | EXPLORATORY research only |
| 4 Decision and risk | Opportunity assessment, strategy suitability, risk, exposure, explanations, act / wait / abstain | NOT STARTED (a paper-only risk gate is designed, unbuilt) |
| 5 Human and execution boundary | Explanations, alerts, explicit approval, permissions, execution kept separate | NOT STARTED. No execution capability exists or is authorised |

Eight responsibilities stay separate (each its own module with its own tests): market intelligence, regime classification, strategy registry, operating profiles, strategy selection, risk management, trade management, performance evaluation. A selector must never pick a strategy just because it did well recently, and every strategy or selector variant counts toward the multiple-testing burden.

## Boundaries
- Research and observation, analysis and recommendation, risk approval, explicit user authorisation, and execution are five separate steps. A recommendation is not an approval; a risk PASS is not an authorisation.
- Every ledger record carries `authorisation: none` unless the owner has authorised otherwise in writing.
- Incomplete bars never create confirmed states: a developing observation is labelled as such. All timeframes use one convention: a bar's information is available only at its **close** time.
- A scanner alert is not a trade signal. A scenario result is not a prediction.
- Scenario engine rule: sample **blocks** of history (preserving sequence and volatility clustering) and state assumptions and sample size. Independent resampling of single candles is not acceptable.
- The risk gate returns PASS, BLOCK or INSUFFICIENT-EVIDENCE; unset limits mean BLOCK, never a default.
- Spread and cost: until historical bid/ask and commission data exist, any cost figure is an assumption and must be labelled so.
