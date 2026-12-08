# AMI skills catalogue

Each skill is an AMI-specific module to be written independently (no dependency on any external project). Status words follow the [master plan](AMI_MASTER_PLAN.md). 'Implemented' means code exists and was run; designs are NOT STARTED.

## Existing analysis skills (asset, timeframes, sentiment, correlations)
- **Status:** IMPLEMENTED (early version here; corrected version with 70 tests lives in `bot-contest`, unmerged). Descriptive only.
- **Purpose and responsibilities:** Describe one instrument or compare timeframes; normalise an explicit sentiment payload; correlate returns.
- **Inputs:** Bars (timestamp_ms, o, h, l, c, v); no data fetching.
- **Outputs:** JSON dictionaries with explicit missing-data reasons.
- **Dependencies:** Local bar files.
- **Evidence required:** None for description; any claim of usefulness needs separate out-of-sample evidence.
- **Validation tests:** Calculation tests and missing-data handling (see the package README).
- **Failure conditions:** Stale or short history gives unknown/refusal, never a guess.
- **Must not:** Imply an edge, call a broker, fetch data or fill forward.

## A. Market opportunity scanner
- **Status:** NOT STARTED
- **Purpose and responsibilities:** Rank instruments that deserve a closer look and say why each was included or excluded.
- **Inputs:** Fresh bars across the universe, volume (tick count only), volatility measures.
- **Outputs:** Ranked list with reasons and data-quality flags.
- **Dependencies:** Layer 1; market-state analysis.
- **Evidence required:** Show that its ranking identifies conditions that differ from random selection, out of sample.
- **Validation tests:** unit tests for calculations and refusal paths; truncation (no look-ahead) test; freshness handling; out-of-sample evidence before any claim of usefulness; explanation present for every inclusion and exclusion.
- **Failure conditions:** No fresh data, or ranking indistinguishable from random.
- **Must not:** Treat an alert as a trade signal.

## B. Event and context intelligence
- **Status:** NOT STARTED, BLOCKED (needs a calendar and news source; none is approved or held)
- **Purpose and responsibilities:** Know what is scheduled or happening around a market and whether it matters to the instrument.
- **Inputs:** Economic calendar, central-bank dates, relevant news with source reliability.
- **Outputs:** Event proximity flags with relevance, confirmed-versus-speculative label.
- **Dependencies:** Layer 1; owner approval for any new source.
- **Evidence required:** Show event proximity changes volatility as hypothesised, out of sample.
- **Validation tests:** Source and timestamp tests; confirmed/speculative separation; no future events leaked into past states.
- **Failure conditions:** Unverified source, event time unknown.
- **Must not:** Present speculation as confirmed; use any provider without approval.

## C. Market state and setup tracking
- **Status:** NOT STARTED as a validated capability (descriptors discussed only; regime-recognition research is not approved and has not been run)
- **Purpose and responsibilities:** Track how a market develops: volatility expansion/contraction, trend/range, setup development and invalidation.
- **Inputs:** Completed bars only, per timeframe.
- **Outputs:** State plus a label: developing or confirmed; invalidation events.
- **Dependencies:** Layer 1; freshness gate.
- **Evidence required:** States must be recognisable using information available at the time and persist long enough to matter (pre-registered study).
- **Validation tests:** unit tests for calculations and refusal paths; truncation (no look-ahead) test; freshness handling; out-of-sample evidence before any claim of usefulness; incomplete-bar test.
- **Failure conditions:** States cannot be told apart in real time, or do not outlast the decisions they inform.
- **Must not:** Confirm a state from an incomplete bar; define states by strategy profit.

## D. Scenario and historical analysis engine
- **Status:** NOT STARTED
- **Purpose and responsibilities:** Compare the present with history and show uncertainty without pretending to forecast.
- **Inputs:** Long causal history; regime labels.
- **Outputs:** Analogue sets, block-bootstrap ranges, sample sizes, stated assumptions.
- **Dependencies:** C; evidence ledger.
- **Evidence required:** Calibration of its ranges on held-out data.
- **Validation tests:** unit tests for calculations and refusal paths; truncation (no look-ahead) test; freshness handling; out-of-sample evidence before any claim of usefulness; block (not single-candle) resampling test; reproducible seeds.
- **Failure conditions:** Too few independent episodes.
- **Must not:** Resample single candles independently; present output as a prediction.

## E. Independent risk and decision gate
- **Status:** NOT STARTED (paper-only design exists; no limits are set)
- **Purpose and responsibilities:** Say PASS, BLOCK or INSUFFICIENT-EVIDENCE for a proposed action.
- **Inputs:** Proposal, market context, portfolio state, owner-approved limits.
- **Outputs:** Decision with every check and reason recorded.
- **Dependencies:** Layers 1 and 2; owner-approved policy.
- **Evidence required:** Isolated simulations including rejections; every limit must be owner-approved.
- **Validation tests:** Unset limit blocks; stale data blocks; each rejection path tested.
- **Failure conditions:** Missing policy, approval or data.
- **Must not:** Invent limits; manufacture confidence; place orders.

## F. Risk budget and exposure analysis
- **Status:** NOT STARTED
- **Purpose and responsibilities:** Understand risk capacity: per-instrument, correlated and total exposure.
- **Inputs:** Positions (paper), volatility, correlations, contract specs.
- **Outputs:** Exposure and concentration report.
- **Dependencies:** E.
- **Evidence required:** Contract and cost data verified before any sizing claim.
- **Validation tests:** Arithmetic tests with known answers; rounding down; minimum-size rejection.
- **Failure conditions:** Unverified contract specs or cost data.
- **Must not:** Size live positions or activate allocation percentages.

## G. Exit and position-management research
- **Status:** NOT STARTED
- **Purpose and responsibilities:** Study stops, targets, time exits and invalidation for existing (paper) positions.
- **Inputs:** Paper trade records with entry-time features.
- **Outputs:** Research findings only.
- **Dependencies:** Evidence ledger.
- **Evidence required:** Out-of-sample comparison with simple baselines and costs.
- **Validation tests:** Ledger replay tests; no look-ahead.
- **Failure conditions:** No cost evidence.
- **Must not:** Run automated execution.

## H. Alerts and monitoring
- **Status:** NOT STARTED
- **Purpose and responsibilities:** Tell the owner about state changes, data problems and limit warnings, with the reason it matters.
- **Inputs:** States, freshness, risk outputs.
- **Outputs:** Alerts with explanation.
- **Dependencies:** C, E.
- **Evidence required:** Alert rate and usefulness reviewed by the owner.
- **Validation tests:** No alert without a reason field; deduplication test.
- **Failure conditions:** Alert storms.
- **Must not:** Send orders or act on its own alerts.

## I. Execution boundary
- **Status:** NOT STARTED, NOT AUTHORISED
- **Purpose and responsibilities:** Keep research, recommendation, risk approval, owner authorisation and execution separate.
- **Inputs:** n/a
- **Outputs:** n/a
- **Dependencies:** All layers.
- **Evidence required:** Separate formal review (stage 8).
- **Validation tests:** Tests that no path reaches a broker.
- **Failure conditions:** n/a
- **Must not:** Anything. No broker or order capability exists or is approved.

## Not in this catalogue yet (deferred)
Strategy suitability, operating profiles, strategy selector and performance evaluation depend on the market-state result and are listed in the master plan as stages 5 to 7. The selector is not to be built until regime recognition is shown to work in real time.
