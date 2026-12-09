# AMI Market Knowledge Master Catalogue
## Market foundations, intelligence, trading models and management — working draft v0.2

**Project:** Artificial Money Intelligence (AMI)  
**Status:** WORKING DRAFT v0.2 — expanded knowledge architecture; not an approved strategy list or operational capability  
**Repository:** `joemoney888/ami-analysis-skills`  
**Branch:** `ami-master-plan-skills-integration`  
**Canonical master plan:** [docs/AMI_MASTER_PLAN.md](AMI_MASTER_PLAN.md)  
**Master-plan branch reference:** https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_MASTER_PLAN.md

---

## 1. Purpose

This catalogue defines the breadth of trading approaches AMI should be capable of understanding, describing, comparing, combining, researching and—only after separate approval—implementing.

AMI is an intelligent trading management system, not a fixed-strategy bot and not merely a research project. Its market knowledge must support broad opportunity discovery and adaptation across available instruments, timeframes and market conditions.

This is an expandable taxonomy, not a finite list. AMI must be able to:
- understand established and emerging strategy families;
- identify the market behaviour or economic mechanism each approach attempts to exploit;
- distinguish a complete strategy from an indicator, pattern, setup, signal, filter or execution technique;
- combine compatible components into clearly specified candidate strategies;
- discover novel combinations and entirely new hypotheses;
- identify when an approach is unsuitable, crowded, unavailable or unsupported by evidence;
- retain negative and inconclusive findings rather than repeatedly rediscovering failed ideas.

A named model is not evidence of an edge. Inclusion here does not mean that a model works, is suitable for AMI's instruments, or is approved for implementation or trading.

## 2. How to read this catalogue

Each family is a knowledge area. Individual models may belong to more than one family. For example, an Opening Range Breakout can be a session-based, volatility-expansion and breakout model. AMD can combine session structure, liquidity behaviour, range development and directional expansion.

AMI should classify each candidate by its underlying mechanism, not only by its marketing name.

### 2.1 Strategy components are not interchangeable

- **Market concept:** an observed or hypothesised feature of market behaviour (for example, a liquidity sweep).
- **Model / setup:** a repeatable pattern or condition that may create an opportunity (for example, a range breakout).
- **Signal:** a time-stamped indication that specified conditions are present.
- **Filter:** a condition used to accept or reject a signal (for example, higher-timeframe trend).
- **Entry / execution method:** how an approved decision is entered and filled (for example, limit order on a retest).
- **Risk method:** sizing, stop, target, exposure and exit rules.
- **Strategy:** a complete, testable set of rules covering market, timeframe, entry, exit, risk, costs, operating conditions and invalidation.
- **Portfolio method:** how multiple strategies or positions are combined and capital is allocated.

A strategy specification must not omit exits, costs, risk, position constraints or failure behaviour.

## 3. Trading model and strategy families

The following families are intentionally broad. The examples are a starting inventory, not a limit.

### A. Trend following and directional continuation

- Classical trend following and time-series momentum
- Moving-average crossovers, slopes and alignment
- Price-structure trends: higher highs/lows and lower highs/lows
- Trend channels and regression channels
- Pullback, retracement and continuation
- Breakout continuation and momentum persistence
- Multi-timeframe trend alignment
- Donchian / channel breakouts
- Parabolic and volatility-adjusted trend systems
- Long-term managed futures / diversified trend
- Adaptive trend filters and trend-strength models

### B. Momentum and acceleration

- Price-rate-of-change momentum
- Relative momentum and cross-sectional ranking
- Intraday momentum and opening drive
- Momentum after news or macro surprises
- Range expansion and displacement
- Volume-confirmed momentum
- Momentum ignition / acceleration hypotheses (must be defined without assuming manipulation)
- Momentum divergence and loss-of-momentum exits
- Residual and sector-relative momentum

### C. Mean reversion and range rotation

- Range high/low fades
- Support/resistance rejection
- VWAP reversion
- Moving-average and band reversion
- Bollinger Bands and Keltner channel reversion
- RSI, stochastic and oscillator extremes (as features, not complete strategies)
- Z-score and deviation-from-equilibrium models
- Intraday overextension reversion
- Value-area rotation, POC reversion and auction balance
- Overnight gap fill / partial fill hypotheses
- Statistical mean reversion in spreads, baskets and residuals
- Volatility-normalised reversion

### D. Breakout, compression and expansion

- Opening Range Breakout (ORB), including alternative opening windows
- Asian, London, European and New York range breaks
- Previous-day / previous-week high-low breaks
- Initial balance and session range breaks
- Inside-bar and narrow-range breaks
- Donchian and price-channel breakouts
- Volatility squeeze and compression-release
- Bollinger Band squeeze / Keltner compression
- Triangle, flag, pennant and wedge breakouts
- Breakout-retest-continuation
- Failed breakout and breakout-failure reversal
- Measured-move and range-projection models

### E. Reversal, exhaustion and failed auction

- Double/triple tops and bottoms
- Head-and-shoulders and inverse structures
- Swing failure and failed auction
- Failed breakout / bull trap / bear trap
- Exhaustion, climax and capitulation
- Blow-off and parabolic reversal
- Divergence-based reversal
- Trend-to-range and range-to-trend transitions
- Gap reversal and opening reversal
- Reversal after volatility or news shock
- Rejection at prior extremes and higher-timeframe levels

### F. Liquidity, stop-run and ICT/SMC-style concepts

These are often grouped under institutional, smart-money or ICT terminology. AMI must translate each term into observable, causal definitions and must not assume that a chart pattern proves the presence or intent of a particular institution.

- Buy-side and sell-side liquidity hypotheses
- Equal highs / equal lows and clustered-extreme levels
- Liquidity sweep, stop run and sweep-and-reclaim
- Swing failure pattern (SFP)
- Turtle Soup and failed-breakout reversal
- Judas swing
- AMD / Power of Three: accumulation, manipulation, distribution
- Session-based AMD variants (e.g. Asian range, London sweep, New York expansion)
- Order blocks and breaker blocks
- Mitigation blocks
- Fair Value Gaps (FVG) and inverse FVG
- Displacement and imbalance
- Market Structure Shift (MSS), Change of Character (CHoCH) and break of structure (BOS)
- Premium/discount dealing ranges and equilibrium
- Optimal Trade Entry (OTE) and Fibonacci-based retracement zones
- Liquidity voids and inefficiencies
- Inducement and nested liquidity hypotheses

For every such concept, AMI must record the precise detection rule, the time at which it becomes knowable, alternative explanations, invalidation and measurable outcomes. Labels such as “institutional”, “smart money” or “manipulation” must not be presented as proven causal explanations without evidence.

### G. Auction market, volume profile and market profile

- Market Profile / TPO
- Volume Profile: fixed-range, session and visible-range variants
- Point of Control (POC), value area high/low
- High-volume and low-volume nodes
- Initial balance and range extension
- Single prints and poor highs/lows
- Acceptance, rejection and failed auction
- Value migration and balance-area development
- Excess and auction completion hypotheses
- Volume-at-price and composite profiles

### H. Order flow, tape reading and market microstructure

- Bid/ask volume and trade classification
- Volume delta and cumulative volume delta (CVD)
- Footprint / cluster charts
- Aggressive buying/selling and trade imbalance
- Absorption and replenishment hypotheses
- Sweep of order-book levels
- Depth-of-market (DOM) and order-book imbalance
- Queue position and queue dynamics
- Spread, quote changes and microprice
- Trade intensity, signed order flow and order-flow toxicity
- Hidden/iceberg liquidity inference (only where data supports it)
- Auction imbalance and opening/closing auction signals
- Tick-level and event-time models

Data limitations must be explicit: broker CFD tick volume, exchange-traded volume, consolidated volume and order-book depth are not equivalent.

### I. Volatility and volatility-regime strategies

- ATR-based range and stop models
- Realised-volatility expansion/contraction
- Implied-versus-realised volatility
- Volatility breakout and volatility targeting
- Volatility clustering and regime switching
- Range-based volatility estimators
- Intraday volatility seasonality
- Volatility carry and volatility risk premium
- Variance / volatility spread approaches
- Volatility dispersion and correlation-volatility relationships
- Volatility-of-volatility models
- Tail-risk and jump-risk models

### J. Statistical arbitrage, relative value and convergence

- Pairs trading
- Cointegration and error-correction models
- Spread and residual mean reversion
- Basket and multi-asset relative value
- Sector-neutral and factor-neutral portfolios
- ETF / index / constituent relationships
- Futures-versus-spot basis
- Calendar spreads and term-structure relationships
- Cross-venue price discrepancies (where executable and lawful)
- Statistical arbitrage and market-neutral portfolios
- Distance, correlation and model-based pair selection
- Relative-value volatility and options spreads

### K. Intermarket and cross-asset models

- Equity index relationships
- Index futures versus cash / ETF relationships
- US dollar and currency relationships
- Bond yields, duration and equity relationships
- Real yields, gold and precious metals
- Oil, energy and commodity relationships
- Commodity currencies and underlying commodity prices
- Credit spreads and risk appetite
- Risk-on / risk-off composites
- Cross-asset momentum and divergence
- Lead-lag hypotheses across instruments
- Correlation breakdown and contagion models

Correlation is not causation; relationships must be tested for stability, timing and regime dependence.

### L. Macro, fundamental and economic-event strategies

- Central-bank policy and rate expectations
- Inflation, employment, growth and activity releases
- Surprise versus consensus models
- Monetary-policy decision and press-conference reactions
- Yield-curve shape and changes
- Fiscal policy, sovereign risk and geopolitical shocks
- Commodity supply/demand and inventory events
- Earnings, guidance and corporate actions (where relevant to the instrument)
- Macro trend and carry
- Event drift, pre-event positioning and post-event repricing
- News sentiment and topic classification
- Scheduled versus unscheduled event response

AMI must distinguish event time, publication time, revision time and when information was actually available. No historical model may use revised or future information prematurely.

### M. Session, time-of-day and calendar effects

- Asian, European, London and New York session models
- Session opens, closes and overlaps
- Opening drive, opening auction and closing auction
- Overnight inventory and overnight range
- Previous session high/low and settlement references
- Lunch-time liquidity and activity changes
- Day-of-week and time-of-day seasonality
- Month-end, turn-of-month and quarter-end
- Holiday and shortened-session effects
- Futures roll, expiry and option-expiry effects
- Fixing windows and benchmark rebalancing windows
- Daylight-saving and timezone transition effects

Session labels and windows must be instrument- and venue-aware. A session pattern must not be assumed to transfer across markets.

### N. Gap, overnight and carry models

- Opening gap continuation and gap fade
- Overnight drift and overnight range break
- Close-to-open and open-to-close effects
- Weekend and holiday gaps
- Futures roll yield and calendar carry
- FX carry and interest-rate differentials
- Financing, swap and borrow-cost-aware positioning
- Dividend, distribution and corporate-action effects
- Basis convergence and funding-rate models

### O. Options, derivatives and volatility-surface models

- Implied volatility level and term structure
- Skew, smile and risk reversals
- Gamma exposure and dealer-hedging hypotheses
- Gamma scalping and delta hedging
- Options flow and open-interest changes (with source limitations)
- Volatility surface relative value
- Calendar, diagonal, vertical and ratio spreads
- Event-volatility premium and post-event volatility crush
- Put/call positioning and expiry pinning hypotheses
- Futures curve, contango, backwardation and roll
- Perpetual futures funding and basis (where relevant)

Options or dealer-positioning explanations must not be inferred from incomplete public data as facts.

### P. Market making, liquidity provision and execution alpha

- Passive market making
- Spread capture
- Inventory-aware quoting
- Order-book imbalance quoting
- Queue-position optimisation
- Adverse-selection avoidance
- Smart order routing
- Execution scheduling (TWAP, VWAP, POV and implementation shortfall)
- Slippage and market-impact models
- Fill-probability and limit-order placement
- Execution timing and spread-regime selection

These are distinct from directional prediction. They require appropriate venue, order-book, fill and transaction-cost data; they may be unsuitable for a retail CFD environment.

### Q. Machine learning, adaptive and hybrid strategies

- Supervised classification and regression
- Probabilistic signal and outcome models
- Unsupervised clustering and market-state discovery
- Hidden Markov models and state-space models
- Change-point detection
- Bayesian updating and online learning
- Reinforcement learning (with strict simulation and safety controls)
- Genetic programming and evolutionary search
- Symbolic regression and rule discovery
- Ensemble models and model stacking
- Meta-labeling and signal-quality estimation
- Adaptive parameter selection
- Causal inference and treatment-effect approaches
- Hybrid rule-based plus statistical systems

Complexity does not imply an edge. All models require leakage control, realistic costs, stability checks, baselines, reproducibility and controls against repeated-selection bias.

### R. Seasonality, calendar and recurring structural effects

- Intraday recurring patterns
- Day-of-week and month-of-year effects
- Turn-of-month and month-end flows
- Holiday effects
- Quarterly rebalancing and index changes
- Futures and options expiry
- Dividend and corporate-action cycles
- Commodity harvest, storage and delivery cycles
- Energy demand and weather-linked seasonality
- Long-horizon historical seasonal tendencies

Seasonality must be evaluated across relevant independent periods and adjusted for structural changes and multiple testing.

### S. Sentiment, positioning and behavioural models

- Survey sentiment and investor confidence
- Futures positioning reports (e.g. COT, with publication lag)
- Retail positioning and broker sentiment (representativeness caveats)
- Fund flows and ETF flows
- Options put/call and skew indicators
- News and social sentiment
- Fear/greed and risk-appetite composites
- Crowding and positioning extremes
- Contrarian sentiment
- Trend-chasing, herding and panic hypotheses
- Narrative and attention cycles

AMI must record source, sample, publication lag, representativeness and revision history. Sentiment is context, not an automatic contrarian signal.

### T. Portfolio construction, allocation and multi-strategy management

- Risk parity and volatility weighting
- Equal risk contribution
- Mean-variance and robust optimisation
- Kelly and fractional-Kelly concepts (not defaults; require conservative constraints)
- Drawdown-aware allocation
- Strategy diversification and correlation control
- Capital allocation across instruments and strategies
- Exposure netting and hedging
- Portfolio-level regime allocation
- Strategy capacity and crowding
- Rebalancing and turnover control
- Portfolio stop / de-risking rules

This family governs how strategies work together; it is not a substitute for independent risk controls.

### U. Instrument- and venue-specific approaches

AMI should understand that different markets have different mechanics and available data. Candidate subdomains include:
- Equity indices and index futures
- Individual equities and ETFs
- FX spot and currency futures
- Government bonds and rates futures
- Energy, metals, agriculture and other commodity futures
- CFDs and broker-specific synthetic products
- Crypto spot, futures and perpetual swaps
- Cash, futures, options and spread products

For each instrument and venue, AMI needs contract specifications, trading hours, tick size/value, liquidity, financing, margin, settlement, expiry, roll, corporate actions and data-quality constraints. A model must not be transferred blindly from one instrument class to another.

### V. Special situations and structural-flow models

- Index inclusion/deletion and reconstitution
- ETF creation/redemption and flow effects
- Corporate actions and earnings gaps
- Futures delivery, expiry and roll pressure
- Benchmark fixing and rebalancing
- Merger, takeover and event-driven situations
- Short-sale constraints and borrow availability
- Regulatory or exchange rule changes
- Forced liquidation and deleveraging hypotheses

These may require specialised data and may be outside AMI's initial instrument universe.

### W. Hybrid, multi-stage and context-dependent models

- Trend + pullback + liquidity sweep
- AMD + market structure shift + displacement / FVG
- Session range + volatility expansion + retest
- Higher-timeframe context + lower-timeframe trigger
- Macro filter + technical entry
- Order-flow confirmation + breakout
- Mean reversion inside a range, trend following after range escape
- Regime-dependent strategy switching
- Multi-signal confluence and weighted evidence
- Strategy ensembles and conditional model selection

Confluence must not be counted as independent confirmation when several signals are derived from the same underlying price data.

### X. AMI-discovered and unnamed strategy families

AMI must not be limited to known human strategy names. It should be able to:
- detect recurring market behaviours not captured by the existing taxonomy;
- identify interactions between instruments, timeframes, sessions, volatility and order flow;
- generate novel, testable hypotheses from causal features;
- discover combinations and conditional rules;
- cluster similar candidates to avoid duplicate testing;
- name and document a candidate only after its behaviour is defined;
- retain the discovery path, search space, rejected variants and evidence;
- add a new family to this catalogue through a documented review.

Novelty is not proof of value. New candidates must pass the same evidence, cost, risk and approval requirements as established models.

## 4. AMD / Power of Three — required knowledge entry

AMD is included as a **market-behaviour framework and candidate setup family**, not a proven standalone strategy.

### 4.1 Concept

- **Accumulation:** a defined period of balance or range formation.
- **Manipulation:** a move beyond a relevant range or liquidity reference that fails to sustain acceptance, potentially trapping breakout participants or triggering stops.
- **Distribution:** subsequent directional expansion away from the range, potentially following a reclaim, displacement or structural shift.

The names describe a proposed sequence. They do not prove deliberate action by a market participant.

### 4.2 Variants AMI should understand

- Session-based AMD (including Asian range / London sweep / New York expansion as one hypothesis, not a universal rule)
- Daily and weekly AMD-like cycles
- AMD within a higher-timeframe dealing range
- Bullish and bearish variants
- Single-sweep, multiple-sweep and failed-AMD cases
- AMD with or without a fair value gap
- AMD with or without a market-structure shift
- Incomplete, overlapping and ambiguous phase sequences

### 4.3 Required measurable definitions

AMI must not label a chart AMD merely by visual resemblance. A future detector specification must define:
- the instrument, venue, timezone and session boundaries;
- the accumulation window and objective range/volatility criteria;
- which high/low or liquidity references are eligible;
- the minimum sweep distance and how spread/noise are handled;
- what constitutes failure to accept beyond the range;
- what constitutes reclaim, displacement or structural confirmation;
- the distribution measurement window and directional outcome;
- invalidation, timeouts, overlapping events and no-event cases;
- when each phase becomes knowable without look-ahead;
- realistic costs and a baseline comparison.

### 4.4 Competing explanations and failure cases

Test whether apparent AMD sequences are better explained by ordinary volatility, session liquidity changes, news shocks, trend continuation, random range breaks or hindsight labelling. Record days with accumulation but no sweep, sweeps without reversal, continuation beyond the range, multiple sweeps, and no directional expansion.

### 4.5 Candidate confirmation components

MSS / BOS / CHoCH, displacement, FVG / IFVG, retests, volume/order-flow change and higher-timeframe context may be tested as separate components. None is mandatory by definition unless a specific AMD variant explicitly requires it.

## 5. Cross-cutting knowledge AMI needs for every family

Every model should be described and evaluated against the following dimensions:

1. **Market hypothesis:** what behaviour or economic mechanism is proposed?
2. **Market scope:** which instruments, venues, sessions and timeframes?
3. **Regime suitability:** in what conditions should it work or fail?
4. **Observable inputs:** what data is required, at what granularity and quality?
5. **Causal detection:** what exact rule identifies the setup using only information then available?
6. **Decision lifecycle:** setup, trigger, entry, exit, invalidation and timeout.
7. **Risk model:** sizing, stop logic, target logic, exposure and worst-case conditions.
8. **Execution model:** order type, spread, slippage, liquidity, fill assumptions and financing.
9. **Evidence:** baseline, sample, out-of-sample design, forward evidence and uncertainty.
10. **Robustness:** parameter sensitivity, subperiods, instruments, regimes and cost stress.
11. **Failure modes:** false positives, missed events, data gaps, structural change and operational blocks.
12. **Dependencies:** news, order book, volume, options, positioning or other specialised sources.
13. **Complexity and capacity:** turnover, market impact, scalability and implementation cost.
14. **Lifecycle status:** idea, specified, approved for research, tested, rejected, inconclusive, approved for implementation, paper-validated, or separately authorised for deployment.

## 6. Evidence and language standards

AMI must separate:
- directly observable market facts;
- measurable statistical descriptions;
- explanatory hypotheses;
- trader terminology and narrative;
- empirically supported relationships;
- validated strategy performance;
- speculation or unsupported claims.

Terms such as “smart money”, “institutional footprint”, “stop hunt”, “manipulation”, “dealer gamma” and “absorption” require careful operational definitions. AMI must not claim to know the intent or identity of market participants from price alone.

A visually recognisable pattern is not automatically predictive. A high win rate alone is not sufficient. All performance claims must include realistic costs, sample construction, uncertainty, drawdown and comparison with appropriate baselines.

## 7. Relationship to the AMI master plan

This catalogue supports the master-plan capabilities:
- Market intelligence;
- Market scanners and opportunity detection;
- News and event intelligence;
- Strategy discovery and adaptation;
- Trading intelligence and opportunity selection;
- Trade management, risk and account protection;
- Learning and performance improvement.

It does not replace the master plan, governance, research register or trading-rule code-development skill specification. It does not authorise code changes in `bot-contest`, data collection, experiments, strategy activation, broker access or trading.

The formal AMI philosophy remains deferred until the other core system capabilities have been built.

## 8. Proposed maintenance and expansion process

When a new model or family is proposed:
1. Check whether it already exists under another name or as a component of an existing family.
2. Record aliases and distinguish genuine variants from marketing renames.
3. Identify the underlying mechanism and required data.
4. Specify observable, causal detection and invalidation rules.
5. Record known failure conditions and competing explanations.
6. Identify whether it is a complete strategy, component, filter, execution method or portfolio method.
7. Add it as an exploratory entry; do not imply approval or performance.
8. Define the research question and evidence requirements before any separately authorised experiment.
9. Preserve negative and inconclusive results and link candidate versions.
10. Review the taxonomy periodically for missing families, new market structures and AMI-discovered behaviours.



## 9. v0.2 knowledge architecture and capability domains

This section adds the missing knowledge domains identified by the independent reviews. The A–X trading-family inventory above is retained; it is not deleted or treated as a ceiling. The six layers organise the whole catalogue and map market foundations, behaviours, trading methods, management and AMI's learning capabilities.

### 9.1 Layer 1 — Market foundations: how markets work

AMI must understand the market and instrument it is analysing before interpreting a pattern or selecting a strategy.

**Participants and incentives**
- Exchanges and other trading venues; brokers and CFD providers; banks; dealers; market makers; liquidity providers; asset managers; hedge funds; pension funds; proprietary firms; corporations; central banks; sovereign entities; retail participants.
- Their different mandates, constraints, horizons, funding needs, hedging needs and incentives.
- Principal versus agency execution, internalisation, broker counterparty models, conflicts of interest and the limits of inferring participant identity from price.
- The distinction between an exchange-traded order book and a broker's OTC or synthetic CFD price stream.

**Venue and market mechanics**
- Order matching, price-time and other priority rules, auctions, continuous trading, tick sizes, minimum price increments, lot sizes, price limits, halts, circuit breakers, short-sale restrictions and venue-specific rules.
- Centralised versus fragmented markets, lit versus off-exchange trading, OTC markets, clearing, settlement and counterparty risk.
- Opening/closing auctions, futures settlement, fixing windows, expiry, delivery and roll mechanics.
- Trading calendars, holidays, early closes, maintenance periods, session overlaps and daylight-saving transitions.

**Instrument mechanics**
- Cash equities, ETFs, indices, futures, options, FX spot/forwards, bonds, rates, commodities, CFDs, spread bets, crypto spot, futures and perpetual swaps.
- Contract multiplier, point/tick value, lot size, quote and settlement currency, minimum order size, margin, leverage, financing, swaps, borrow, dividends, distributions, corporate actions, expiry, roll and cash adjustments.
- Differences between an index value, cash index, ETF, futures contract and broker CFD referencing the same underlying market.
- Instrument-specific stop-distance, order-size, trading-hour and margin rules. Never assume a model transfers unchanged between instruments or brokers.

**Data semantics and provenance**
- Bid, ask, mid, last, mark, index and settlement prices; OHLC construction; tick volume versus exchange volume, consolidated volume and actual traded volume.
- Timestamp conventions, time zones, daylight-saving changes, event time versus publication time, bar close time, delayed data, missing intervals, duplicate ticks, bad ticks and vendor differences.
- Revised versus point-in-time data, survivorship, corporate-action adjustments, futures continuous-contract construction and roll adjustments.
- Data granularity, latency, historical depth, licensing, availability, reliability and update frequency.
- Every model must state which exact fields it needs and what cannot be inferred from its source.

**Costs, liquidity and constraints**
- Spread, commission, financing/swap, borrow, slippage, market impact, partial fills, rejection, requotes and execution delay.
- Liquidity by session, depth, volatility and order size; spread widening around news, rollover and market closures.
- Broker-specific dealing rules, margin changes, stop-out, guaranteed-stop terms where applicable, negative-balance rules and operational restrictions.
- Regulatory, legal and conduct constraints. AMI must not use or recommend spoofing, layering, wash trading, front-running, insider information, market manipulation or breach of broker/venue rules.

### 9.2 Layer 2 — Market behaviour and intelligence

This layer describes what the market is doing, without prematurely deciding what trade to place.

- Market structure and price behaviour: directional trends, swings, higher highs/lows, lower highs/lows, ranges, balance, channels, support/resistance, breakouts, failed breakouts, retests, reversals, gaps and structural transitions.
- Auction behaviour: acceptance, rejection, value migration, excess, balance, imbalance and failed auction.
- Volatility: level, clustering, compression, expansion, jumps, intraday seasonality, volatility-of-volatility and changing liquidity.
- Momentum and participation: acceleration, deceleration, breadth, divergence, volume participation and order-flow evidence where available.
- Market regimes: trend, range, high/low volatility, high/low liquidity, event-driven, transitional, mixed and uncertain states. Regimes may overlap; AMI must be able to report uncertainty rather than force every market into one label.
- Intermarket and macro context: rates, yields, currencies, credit, commodities, equity indices, volatility products, central-bank policy and economic events.
- Sentiment and positioning: source-aware surveys, COT, ETF/fund flows, options positioning, retail positioning and news/social measures, with publication lags and representativeness limits.
- Session and calendar context: overnight inventory, opening/closing behaviour, session overlap, fixing, expiry, holidays, rebalancing and daylight-saving effects.

**Regime and suitability record**
For each regime or condition, document:
1. Observable variables and exact calculation.
2. Data source, granularity and decision-time availability.
3. Detection and transition rules, including an uncertain/unknown state.
4. Persistence, transition frequency and time-decay assumptions.
5. Strategies expected to suit, fail or require caution in that condition.
6. Evidence class, sample size, uncertainty and known failure cases.

The condition-to-strategy map is a hypothesis and decision aid, not a guarantee. A strategy may be suitable only within a measurable subset of conditions.

### 9.3 Layer 3 — Trading approaches, models and tools

The original A–X families remain the primary inventory. The following explicit additions and definitions apply.

**Classical schools and pattern vocabularies**
- Wyckoff schematics and events: springs, upthrusts, signs of strength/weakness, last points of support/supply, tests and re-accumulation/re-distribution.
- Dow Theory, Elliott Wave, Gann methods, Ichimoku, Darvas, point-and-figure, pivot methods, candlestick pattern families and classical chart formations.
- Treat schools as vocabularies and candidate model families. Record competing interpretations, objective pivot/level rules, confirmation, invalidation and hindsight risks.

**Harmonic analysis**
- ABCD, Gartley, Bat, Butterfly, Crab, Deep Crab, Shark and Cypher patterns.
- Define pivot selection, Fibonacci ratio ranges and tolerances, pattern completion zone, confirmation, invalidation, maximum completion delay and incomplete/failed pattern handling.
- Specify whether pivots are confirmed only after later bars; a detector must not backdate a pivot or use future bars at the decision time.
- A geometric completion is not proof of reversal or predictive value.

**Momentum and indicator tools**
- RSI: fixed thresholds only as one possible interpretation; include trend-dependent ranges, centreline behaviour, slope, regular and hidden divergence, failure swings, multi-timeframe context and momentum deterioration.
- MACD, Stochastic, CCI, Williams %R, ROC, ADX/DMI, moving averages, Bollinger Bands, Keltner Channels, ATR and other relevant momentum, trend, volatility and breadth measures.
- Record formula, lookback, smoothing, price input, timeframe, normalisation, warm-up, missing-data behaviour and parameter sensitivity.
- Indicators are features or tools, not complete strategies by themselves. Assess incremental information against simple price-based baselines and avoid counting correlated indicators as independent confirmation.

**VWAP**
- Session VWAP, anchored VWAP, event-anchored and multi-session VWAP, standard-deviation/deviation bands, slope, price location, reclaim/rejection, continuation and reversion hypotheses.
- VWAP execution benchmarking (TWAP/VWAP/POV and implementation shortfall) must be distinguished from directional VWAP trading signals.
- Specify anchor selection, reset rules, session/timezone, price and volume fields, band calculation and when the value becomes available.
- State whether volume is exchange volume, consolidated volume, tick volume or a proxy. CFD tick volume must never be represented as exchange-traded volume.

**Options positioning and GEX**
- Positive/negative gamma estimates, gamma-flip estimates, strike concentrations, expiry/0DTE effects, implied volatility, skew, term structure, open interest, options volume and dealer-hedging hypotheses.
- Record source, timestamp, contract coverage, option type, expiry, calculation method, assumptions about dealer positioning and uncertainty.
- GEX is a modelled estimate. Public options data does not directly reveal the identity, inventory or intent of dealers. Never state that a gamma level will mechanically pin or direct price.
- Distinguish options-market context from an executable options strategy. Data availability and instrument access must be checked.

**Econometrics, signal processing and alternative representations**
- ARIMA, GARCH, HAR-RV, Ornstein–Uhlenbeck, Kalman filters, cointegration, Hurst/long-memory, variance ratio, autocorrelation, entropy, wavelets, state-space models and change-point methods.
- Volume, dollar, range, Renko, imbalance and other event-based bars; document transformation rules and information loss.
- Triple-barrier labels, purged/embargoed validation, sample weighting and leakage-safe feature construction as research methods, not market edges in themselves.

**Additional model families and specialist domains**
- Cross-sectional value, quality, size, low-volatility, momentum, carry, factor rotation, crowding and factor timing.
- Digital-asset-native funding/basis, liquidations, open interest, exchange flows, on-chain measures, tokenomics, unlocks, stablecoin and 24/7 calendar effects.
- Rates and credit models, yield-curve and spread behaviour, volatility products, single-stock instruments and other specialist markets where permitted data and operational feasibility exist.
- Portfolio methods such as risk parity, hierarchical risk parity, CVaR, robust optimisation and Black–Litterman; these are allocation/risk methods, not standalone entry signals.
- Relative-value extensions: Kalman hedge ratios, copula tail dependence, PCA residuals, triangular FX relationships, currency strength and cross-asset correlation changes.

### 9.4 Layer 4 — Trade and position management

This is a first-class knowledge domain covering the full lifecycle after an opportunity is selected.

**Entry and initial protection**
- Market, limit, stop and stop-limit entries; passive versus aggressive execution; entry on breakout, retest, pullback, reclaim or confirmation.
- Initial stop placement by fixed distance, volatility, market structure, invalidation level or time.
- Stop buffers, spread-aware placement, gaps, slippage, rejected orders and cases where the planned stop cannot be relied upon.

**Managing an open position**
- Fixed targets, measured targets, multiple targets, partial exits and scale-out schedules.
- Break-even movement: trigger definitions, cost-inclusive break-even, stop movement, and the risk that premature break-even exits reduce expectancy.
- Trailing methods: fixed distance, ATR/volatility, swing/structure, moving average, channel, chandelier, time and adaptive trails.
- Pyramiding and adding to winners, scaling down, reducing exposure and position netting.
- Maximum holding time, session-end, overnight/weekend, rollover and event-based exits.
- Exit on thesis invalidation, market-structure change, momentum deterioration, volatility/liquidity change or strategy-condition failure.
- Stop-and-reverse as a separately specified decision, not an automatic consequence of a stop-out.

**Position state and recovery behaviour**
- Track initial risk, current stop risk, open/unrealised P&L, realised P&L, accrued costs, partial fills, remaining quantity and lifecycle state.
- Grid, martingale, anti-martingale, averaging down, hedge-lock and recovery systems must be understood and classified. Unbounded or loss-escalating recovery behaviour must be explicitly identified as unsafe and rejected unless a separately approved, bounded risk case demonstrates otherwise.
- No stop removal, uncontrolled averaging down or hidden escalation of exposure.

Every management method needs exact triggers, order behaviour, costs, edge cases, failure modes and tests. A management technique must not be called effective simply because it improves a chart or one backtest.

### 9.5 Layer 5 — Risk and account protection

This is the knowledge map for risk decisions; it does not assert that AMI's integrated risk capability is complete.

**Core mathematics**
- Reward-to-risk ratio, break-even win rate and expectancy before costs and after all relevant costs.
- For a simplified fixed-loss/fixed-win trade with no costs: break-even win rate = loss size / (loss size + win size). For a 1R loss and an RR multiple of R, this is 1 / (1 + R).
- Net expectancy must account for spread, commission, slippage, financing/swap, partial fills and other instrument-specific costs. Variable winners/losses require the actual outcome distribution, not a single nominal RR.
- Win rate alone is not a measure of profitability. Include average win/loss, payoff distribution, tail losses, drawdown and uncertainty.

**Sizing and exposure**
- Fixed fractional, fixed monetary risk, volatility targeting, stop-distance sizing and instrument-aware contract/lot conversion.
- Aggregate open risk, correlated positions, concentration, sector/currency/underlying exposure, netting and hedges.
- Leverage, margin utilisation, margin calls, stop-out, gap risk, liquidity risk, currency conversion and account equity changes.
- Portfolio allocation, risk contribution, diversification, capacity and strategy overlap.

**Account protection and operational risk**
- Per-trade, daily, weekly and total drawdown controls; loss streaks; exposure ceilings; kill switches; fail-safe behaviour; stale/missing data blocks; broker disconnects; rejected/cancelled orders; duplicate orders; partial fills and restart/recovery.
- Distinguish realised-loss controls from total equity/open-risk controls. Define how open positions and pending orders are treated.
- Stress spread widening, slippage, gaps, market closures, volatility shocks and correlated losses.

**Mandatory existing-work audit before new risk design**
- Inspect joemoney888/bot-contest and the current AMI master plan before proposing new risk code or declaring a capability missing.
- Map each relevant component as implemented, partial, specified only, tested, untested or absent; inspect sizing, 1R, stops/targets, break-even/trailing, cost-in-R, daily loss stops, kill switches, exposure limits and drawdown metrics.
- Check whether tests actually cover the claimed behaviour, including open risk, pending orders, partial fills, failure/restart cases and costs.
- Reconcile contest/research code with the intended integrated AMI capability. Contest-specific limits are not automatically approved production settings.
- Reuse and improve existing components where appropriate. Do not duplicate existing functionality or treat partial foundations as a complete production risk engine.
- This catalogue entry is not authority to change code, tests, limits, broker configuration or trading behaviour.

### 9.6 Layer 6 — Discovery, learning, monitoring and improvement

AMI must be capable of searching broadly, learning from evidence and improving through controlled steps.

**Scanning and opportunity coverage**
- Scan the approved instrument universe and relevant timeframes on a continuous or scheduled basis.
- Detect developing conditions as well as completed patterns.
- Track instruments, sessions, strategy families and conditions searched; report coverage gaps, unavailable data and operational blocks.
- Rank and deduplicate candidate opportunities; explain why an instrument/setup was included, excluded, deferred or rejected.
- Separate a strategy not finding a setup from a scanner failing to cover the market or from a genuine safety/data block.
- A no-trade day must have a clear explanation of what was searched and why no candidate qualified. AMI must not force a trade to satisfy a daily target.

**News and event intelligence**
- Scheduled macro releases, central-bank events, earnings/corporate actions, unexpected news and relevant geopolitical developments.
- Source credibility, corroboration, publication time, event time, revision time, decision-time availability and instrument relevance.
- Distinguish confirmed facts, estimates, interpretation and speculation.
- Record market reaction and post-event behaviour without assuming causation from timing alone.
- News alerts are context and investigation triggers, not automatic trade instructions.

**Conditional edge and Goldilocks hypothesis**
- A strategy candidate may perform only when conditions are within a particular measurable range; a weak aggregate average does not alone prove that every conditional version is useless.
- Conditions must be defined using information available before the decision, not selected retrospectively after observing outcomes.
- Record the condition's frequency, sample size, uncertainty, transition behaviour and the candidate's performance inside and outside it.
- Compare with matched baselines and null models; account for multiple testing, candidate-selection bias, realistic costs, holdout integrity and prospective recognition.
- Test whether AMI can identify the condition in real time and whether the conditional edge persists out of sample and forward.
- Keep this as a discovery hypothesis until evidence supports it. Do not label a candidate profitable from a favourable subgroup selected after the fact.

**Strategy lifecycle and learning**
- Hypothesis generation, specification, candidate registry, similarity/deduplication, evaluation, approval, paper/shadow monitoring, promotion, pause, review, adaptation, replacement and retirement.
- Monitor rolling performance, uncertainty, regime attribution, decay, change points, crowding, capacity, turnover and implementation drift.
- Define retirement and reactivation rules with hysteresis so strategies do not repeatedly switch on/off due to noise.
- Preserve rejected and inconclusive candidates and the full search history.
- Learn from pre-session forecasts, decisions, trades, losses, missed opportunities and no-trade days. Preserve the original forecast/report; do not rewrite it after the outcome.
- The existing AMI learning/research loop in bot-contest must be inspected and extended where appropriate. Do not create a competing loop.
- Learning may propose changes; it must not silently alter live strategy rules, risk limits or execution behaviour. Promotion requires separate approval.

### 9.7 Daily market intelligence and self-review capability

The intended production capability includes two pre-session reports and two session-close reviews on each relevant trading day:

1. **One hour before London open:** identify markets AMI favours, candidate opportunities and directions, the conditions required, the reason in plain English, invalidation and uncertainty.
2. **At London close:** compare the original forecast with actual market behaviour; explain what was right, wrong, missed or unavailable and why.
3. **One hour before New York open:** update the view using the latest available information and London session; identify new, changed or invalidated opportunities.
4. **At New York close:** review the original New York forecast against actual behaviour and record lessons.

Reports must be plain English and preserve the original forecast. Distinguish correct analysis with a losing trade, incorrect analysis with a profitable outcome, a missed opportunity, a valid no-trade decision and a search/coverage failure. This is a future capability requirement, not an existing operational service or permission to place trades.

### 9.8 Data-feasibility labels

Every model and relevant knowledge entry must identify its data requirements using one or more of these labels:

- **Current approved data:** only after source, fields, coverage and permission are verified.
- **Additional public data required:** not assumed to be available now.
- **Owner-approved provider/source required:** no subscription, connection, collection or refresh without explicit approval.
- **Not reliably inferable in current environment:** for example, exchange order-book depth or actual dealer inventory from ordinary CFD candles.
- **Instrument/venue dependent:** only feasible for specified instruments, venues or brokers.

Also record required history, granularity, latency, timestamp quality, update frequency, licensing, revisions, survivorship and data cost. A model must not claim to observe information its source does not contain.

### 9.9 Cross-cutting entry template

Each catalogue entry should, where applicable, record:
1. Name, aliases and family/layer.
2. Component type: mechanism, school, indicator, setup, signal, filter, execution, management, risk, strategy, portfolio method or meta-capability.
3. Hypothesis and observable behaviour.
4. Instruments, venues, sessions and timeframes.
5. Required fields, source, granularity and feasibility label.
6. Exact decision-time detection rule and look-ahead risks.
7. Entry, exit, invalidation, timeout and lifecycle.
8. Regime suitability, failure conditions and competing explanations.
9. Costs, liquidity, execution and capacity.
10. Risk, sizing, exposure and account constraints.
11. Evidence class, baseline/null, sample size, uncertainty and selection history.
12. Dependencies, complexity and operational constraints.
13. Status: concept, specified, approved for research, tested, rejected, inconclusive, approved for implementation, paper/shadow observed, or separately authorised for deployment.

### 9.10 Taxonomy and alias maintenance

- Preserve the original A–X families as the strategy inventory while mapping them into the six layers.
- Separate mechanisms, schools, terminology, indicators, setups, signals, filters, execution, management, risk, complete strategies, portfolio methods and system capabilities.
- Maintain an alias/cross-reference index to prevent duplicate entries and inconsistent definitions.
- Reconcile overlapping session/calendar families M and R while preserving intraday session effects versus multi-day/annual recurring effects.
- Cross-link concepts appearing in multiple layers rather than duplicating their definitions.
- Keep an explicit extension area for new and AMI-discovered models. The catalogue must never become a ceiling on AMI's ability to discover opportunities.

### 9.11 Master-plan capability traceability

| Master-plan capability | Catalogue coverage |
|---|---|
| 1. Market data and operational foundations | Layer 1; data-feasibility labels; costs and venue constraints |
| 2. Market intelligence | Layer 2; market structure, behaviour and regimes |
| 3. Market scanners | Layer 6; scanning and opportunity coverage |
| 4. News and event intelligence | Layer 6; news/event intelligence |
| 5. Strategy discovery and adaptation | Layer 3 and Layer 6; candidate registry, conditional suitability and lifecycle |
| 6. Trading intelligence and opportunity selection | Layers 2, 3 and 6; ranking and condition-to-strategy suitability |
| 7. Trade management | Layer 4 |
| 8. Risk and account protection | Layer 5; existing-work audit required |
| 9. Learning and performance improvement | Layer 6; forecast/trade review and controlled learning |
| 10. Controlled validation and execution readiness | Evidence standards, data feasibility, authority gates and lifecycle status |


## 10. Current status and next work

- **Catalogue status:** WORKING DRAFT v0.2 — expanded six-layer knowledge architecture; owner review remains open.
- **Market knowledge capability:** NOT STARTED as a validated operational capability; this document is a knowledge specification, not an operational system.
- **AMD detector:** NOT SPECIFIED / NOT IMPLEMENTED; AMD remains an observable-behaviour framework requiring a separate specification and approval.
- **Trading models in this document:** taxonomy entries only; none is approved by virtue of inclusion.
- **Research, data collection, backtests, code implementation, provider connections, broker access, strategy activation and trading:** not authorised by this document.

The v0.2 expansion incorporates the consolidated Claude, GLM and ChatGPT review findings and the owner's explicit requests for VWAP, GEX, harmonics and RSI. Next work should be a focused owner review of any remaining omissions and then separate planning of implementation tasks. Before any risk-system design, complete the existing-work audit in bot-contest; before any learning-loop design, inspect the existing loop and extend it rather than creating a competing one. The catalogue does not authorise either audit to modify code, run experiments or change trading configuration.
