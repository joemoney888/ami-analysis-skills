# AMI Market Knowledge Master Catalogue
## Trading models and strategy families — working draft v0.1

**Project:** Artificial Money Intelligence (AMI)  
**Status:** WORKING DRAFT — for owner review; not an approved strategy list  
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

## 9. Current status and next work

- **Catalogue status:** WORKING DRAFT v0.1.
- **Market knowledge capability:** NOT STARTED as a validated operational capability.
- **AMD detector:** NOT SPECIFIED / NOT IMPLEMENTED.
- **Trading models in this document:** taxonomy entries only; none is approved by virtue of inclusion.
- **Research, data collection, backtests and implementation:** not authorised by this document.

Recommended next stage: independent completeness and architecture review of this catalogue by GLM, Claude and ChatGPT using the same master-plan reference. Ask reviewers to identify missing families, overlaps, ambiguous terminology, data feasibility and unsuitable assumptions. Do not ask them to code, collect data, run experiments or alter trading configuration.
