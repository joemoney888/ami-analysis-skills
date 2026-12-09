# AMI Market Knowledge Catalogue v0.2 — Consolidated Amendment Specification

**Project:** Artificial Money Intelligence (AMI)  
**Status:** OWNER-REVIEW DRAFT — proposed amendments only; not approved for implementation  
**Date:** 9 December 2026  
**Repository:** `joemoney888/ami-analysis-skills`  
**Branch:** `ami-master-plan-skills-integration`  
**Target catalogue:** `docs/AMI_MARKET_KNOWLEDGE_MASTER_CATALOGUE.md` (working draft v0.1)  
**Review source:** Claude, GLM and ChatGPT independent reviews  
**Canonical master plan:** `docs/AMI_MASTER_PLAN.md`  
**Master-plan link:** https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_MASTER_PLAN.md  
**Master-plan file blob SHA observed for this review:** `fcbbc3ae34f05292db5ae8af93d08513ada34690`  
**Catalogue review target commit reported by reviewers:** `4662a99c3a01a1c9658fc0075c66e91e154ff986`

---

## 1. Purpose and decision requested

This specification consolidates the independent completeness reviews of Market Knowledge Master Catalogue v0.1 by Claude, GLM and ChatGPT, together with additional owner-requested knowledge areas: VWAP, GEX, harmonic patterns and RSI.

It proposes a structured amendment to create catalogue v0.2. It is not the revised catalogue itself and does not authorise implementation, research, data collection, backtesting, broker access, strategy activation or trading.

**Decision requested from the owner:** approve, reject or amend the proposed catalogue structure and amendment scope. Individual research, code, data-provider, integration and deployment permissions remain separate.

## 2. Canonical AMI direction — mandatory alignment

Every contributor must read the canonical master plan before work:

- Repository: `joemoney888/ami-analysis-skills`
- Branch: `ami-master-plan-skills-integration`
- File: `docs/AMI_MASTER_PLAN.md`
- Link: https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_MASTER_PLAN.md

AMI means **Artificial Money Intelligence**. It is intended to become an intelligent automated trading management system, not merely a research project or a fixed-strategy bot.

The catalogue must support the master-plan capabilities: market data and operations; market intelligence; scanners; news and event intelligence; strategy discovery and adaptation; opportunity selection; trade management; risk and account protection; learning and performance; and controlled validation/execution readiness.

The master plan remains authoritative. If this specification or the catalogue conflicts with it, report the conflict rather than silently changing AMI's direction. Each future handover must state the exact master-plan branch and commit actually read.

## 3. Independent review outcome

All three reviewers returned the same overall verdict:

**GOOD_FOUNDATION_WITH_GAPS**

They agreed that v0.1 has broad strategy-family coverage, useful evidence discipline and an appropriate expandable-taxonomy principle. They did not recommend discarding or wholly restructuring the catalogue.

The common material gaps are:

1. Foundational market knowledge: participants, incentives, venues, instrument mechanics, CFD environment and data semantics.
2. Explicit market-regime knowledge and condition-to-strategy suitability.
3. Trade and position management as a first-class knowledge domain.
4. Risk and account-protection knowledge as a first-class domain, while reusing and auditing existing implementation.
5. Execution, transaction costs and operational constraints.
6. Strategy lifecycle monitoring, decay, pausing and retirement.
7. Better representation of scanners, news intelligence and daily opportunity coverage.
8. Data-source feasibility and explicit limits on what can be inferred from available data.
9. A clearer taxonomy separating foundations, market behaviours, trading approaches, management and meta-capabilities.

Claude and GLM also identified specialist additions including classical charting schools, econometrics, alternative bar types, digital assets, rates and credit, systematic factors, portfolio methods, candidate similarity and evidence classification.

## 4. Proposed six-layer knowledge architecture

The existing A–X families should be retained as useful inventory, but reorganised and cross-referenced within the following six layers. This is a structural organisation, not a deletion of existing material.

### Layer 1 — Market foundations

How markets and instruments work:

- Participants, incentives and roles: exchanges, brokers, banks, dealers, market makers, funds, institutions, liquidity providers and retail participants.
- Venue mechanics: order matching, auctions, tick sizes, price limits, halts, circuit breakers, short-sale and venue rules.
- Instrument mechanics: cash equities, ETFs, indices, futures, options, FX, CFDs, spread bets, bonds, commodities, crypto spot, futures and perpetuals.
- Contract specifications, point value, lot size, settlement, expiry, roll, dividends, financing, swaps, borrow, margin and account currency.
- Data semantics: bid, ask, mid, last, tick volume, exchange volume, consolidated volume, order-book data, timestamps, time zones, daylight-saving changes, revisions, bad ticks and vendor differences.
- Market hours, sessions, holidays, early closes, maintenance windows and venue-specific operating constraints.
- Transaction-cost foundations: spread, commission, slippage, financing, market impact and liquidity.
- Regulatory, broker and operational restrictions.

### Layer 2 — Market behaviour and intelligence

How observable market conditions develop:

- Price structure, trends, ranges, support/resistance, channels, breakouts, failed breakouts, retests, reversals and transitions.
- Volatility level, volatility clustering, compression, expansion, jumps and changing liquidity.
- Momentum, acceleration, exhaustion, divergence and breadth.
- Auction behaviour, volume distribution, acceptance, rejection and value migration.
- Order flow, trade imbalance, absorption hypotheses and order-book behaviour where supported by data.
- Session structure, overnight inventory, opens, closes, overlaps and calendar effects.
- Intermarket, macro, sentiment, positioning and event context.
- Market-regime taxonomy, regime transitions and uncertainty.
- VWAP and anchored VWAP.
- Options positioning and GEX intelligence, subject to data-quality limitations.

### Layer 3 — Trading approaches, models and tools

The existing A–X families remain the principal inventory, expanded to include:

- Classical technical-analysis schools and aliases: Wyckoff, Dow Theory, Elliott Wave, Gann, Ichimoku, harmonic analysis, candlestick methods, point-and-figure, Darvas and pivots.
- Harmonic patterns: ABCD, Gartley, Bat, Butterfly, Crab, Deep Crab, Shark and Cypher; incomplete patterns, completion zones, invalidation and failed patterns.
- Indicator families: RSI, MACD, Stochastic, CCI, Williams %R, ROC, ADX/DMI, moving averages, Bollinger Bands, Keltner Channels and other momentum, trend, volatility and breadth tools.
- Fibonacci tools and measured structures, with ratios treated as candidate definitions rather than inherent market laws.
- VWAP models: session VWAP, anchored VWAP, bands/deviation, reclaim, rejection, continuation, reversion and execution benchmarking.
- Options intelligence: Greeks, gamma exposure, gamma flip, strike concentrations, open interest, implied volatility, skew, term structure, expiry and 0DTE behaviour.
- GEX / dealer-hedging hypotheses, explicitly distinguished from directly observed dealer positioning.
- Statistical and econometric methods: ARIMA, GARCH, HAR-RV, Ornstein–Uhlenbeck, Kalman filters, cointegration, Hurst/long-memory, variance ratio, autocorrelation, entropy, wavelets and state-space methods.
- Alternative bars: volume, dollar, range, Renko, imbalance and other event-based representations, with transformation limitations recorded.
- Systematic factors and risk premia: value, quality, size, low volatility, momentum, carry, factor rotation, crowding and momentum crashes.
- Additional instrument families: digital assets, rates, credit, volatility products, single-stock instruments and other markets only where data and operational feasibility can be established.
- Hybrid and AMI-discovered unnamed models.

### Layer 4 — Trade and position management

A complete lifecycle knowledge domain:

- Entry types and entry timing.
- Initial stop placement and invalidation.
- Fixed, volatility-based, structure-based and time-based stops.
- Fixed targets, measured targets, multiple targets and partial exits.
- Break-even rules and the conditions under which moving a stop may damage expectancy.
- Trailing-stop families and dynamic stop adjustment.
- Scaling in, scaling out, pyramiding and position reduction.
- Maximum holding time, session exits, overnight/weekend rules and event exits.
- Momentum, structure and thesis deterioration exits.
- Stop-and-reverse concepts.
- Position state, open risk, realised/unrealised P&L and trade lifecycle monitoring.
- Recognition and explicit rejection controls for unsafe recovery behaviours such as martingale and uncontrolled averaging down.

This layer describes management knowledge. It does not authorise changes to the existing trading engine.

### Layer 5 — Risk and account protection

A dedicated knowledge domain covering:

- Reward-to-risk, break-even win rate and expectancy, both before and after costs.
- Position sizing: fixed fractional, fixed risk, volatility targeting and instrument-aware sizing.
- Risk per trade, open risk, aggregate exposure, correlated exposure and concentration.
- Daily loss limits, drawdown, loss streaks and account-level stop conditions.
- Leverage, margin, liquidation, stop-out, gaps and tail risk.
- Portfolio risk, strategy allocation, diversification and risk contribution.
- Risk under spread widening, slippage, market closures and operational failure.
- Kill switches, fail-safe behaviour, stale/missing data blocks and recovery controls.

**Existing-work audit requirement:** before designing new risk functionality, audit `joemoney888/bot-contest` and the AMI master plan. Map each capability as implemented, partially implemented, specified only, tested, untested or missing. Reuse and improve existing components where appropriate. Do not treat contest-specific limits as approved AMI production settings. This catalogue amendment must not duplicate code or imply that the integrated AMI risk capability is complete.

### Layer 6 — Discovery, learning, monitoring and improvement

- Market scanning across approved instruments and timeframes.
- Opportunity coverage and explanation of included/excluded markets.
- News and economic-event intelligence, source reliability and publication-time awareness.
- Condition-to-strategy suitability matrix.
- Strategy generation, combination and hypothesis grammar.
- Candidate similarity and duplicate detection using signal correlation, event overlap, parameter distance, trade-set overlap and behavioural fingerprints.
- Research and evidence classification.
- Strategy monitoring, decay detection, regime attribution, crowding and capacity.
- Pause, review, improve, replace and retire lifecycle.
- Learning from forecasts, trade outcomes, missed opportunities and no-trade days.
- Controlled promotion gates; discovery or learning must not silently alter live trading behaviour.

The existing AMI learning/research loop must be inspected and extended where appropriate. Do not create a competing loop.

## 5. Owner-requested additions: VWAP, GEX, harmonics and RSI

These four subjects must be explicit, not buried in generic family examples.

### 5.1 VWAP

Include session VWAP, anchored VWAP, standard-deviation or other clearly defined bands, price/VWAP relationship, reclaim/rejection, slope, deviation, multi-session anchors and execution benchmarking.

Specify required volume source and whether the instrument's volume is exchange volume, consolidated volume, tick volume or a proxy. Do not treat CFD tick volume as exchange-traded volume.

### 5.2 GEX and options positioning

Include positive/negative gamma estimates, gamma-flip estimates, strike-level concentrations, expiry and 0DTE effects, implied volatility, open interest, dealer-hedging hypotheses and possible volatility feedback effects.

Record the source, timestamp, contract coverage, calculation assumptions, positioning assumptions and uncertainty. Public options data does not automatically reveal dealer inventory or intent. GEX is an estimate, not a direct observation of dealer behaviour.

### 5.3 Harmonic analysis

Include ABCD, Gartley, Bat, Butterfly, Crab, Deep Crab, Shark and Cypher. Define the pivot-selection method, Fibonacci ratio tolerances, completion zone, confirmation options, invalidation, time limit and incomplete/failed pattern handling. Avoid retrospective pivot selection and look-ahead.

### 5.4 RSI and momentum indicators

Expand RSI beyond a simple 70/30 threshold. Include divergence, hidden divergence, failure swings, centreline behaviour, trend-dependent RSI ranges, slope, multi-timeframe interpretation and momentum deterioration.

Add a wider indicator taxonomy including MACD, Stochastic, CCI, Williams %R, ROC, ADX/DMI and other relevant families. Indicators are features or tools, not complete strategies by themselves. Their incremental information should be assessed against simpler price-based baselines.

## 6. Market regimes and the Goldilocks / conditional-edge principle

AMI must not assume a strategy either works universally or is universally useless because its aggregate average is weak.

The catalogue should describe conditional suitability:

- Define market conditions using variables knowable at the decision time.
- Specify the conditions under which a model is expected to work, fail or remain uncertain.
- Distinguish genuine conditional behaviour from hindsight segmentation.
- Record how often each condition occurs and whether the sample is sufficient.
- Compare condition-specific results against matched baselines and appropriate null models.
- Account for multiple testing, candidate-selection bias, costs and out-of-sample performance.
- Test whether the condition can be recognised prospectively, not merely labelled after the outcome.
- Include transition states and uncertainty rather than forcing every observation into a regime.

This preserves the owner's Goldilocks hypothesis: some candidates may have value only when the market is neither too hot nor too cold. It remains a hypothesis until prospectively recognisable conditions and robust evidence support it.

## 7. Scanner and news-intelligence requirements

The catalogue must explicitly support master-plan capabilities 3 and 4.

Scanner knowledge should include:

- Instrument-universe coverage and timeframe coverage.
- Continuous or scheduled scanning requirements.
- Detection of developing conditions, not only completed chart patterns.
- Ranking and prioritisation of opportunities.
- Duplicate-alert suppression and alert lifecycle.
- Reasons an instrument or setup is included, excluded or deferred.
- Data-quality and operational blocks.
- Coverage reporting that exposes gaps in AMI's search.

News intelligence should include:

- Scheduled economic releases and central-bank events.
- Unexpected news, corporate events and geopolitical developments where relevant.
- Source credibility, corroboration and uncertainty.
- Publication time, event time, revision time and actual decision-time availability.
- Event relevance by instrument and market.
- Distinction between confirmed facts, estimates, interpretation and speculation.
- Market reaction, repricing, volatility and post-event behaviour.

A scanner alert or news interpretation is an opportunity to investigate, not an automatic trade instruction.

## 8. Data-feasibility labels

Every knowledge entry and model should carry one or more feasibility labels:

1. **Available from current approved data** — only after the actual source and fields are verified.
2. **Requires additional public data** — not currently assumed available.
3. **Requires owner-approved provider/source** — no collection, subscription or refresh without approval.
4. **Not reliably inferable in the current environment** — for example, exchange order-book depth or dealer positioning from ordinary CFD candles.
5. **Instrument/venue dependent** — feasible only for specified markets or venues.

Record minimum granularity, history, timestamp quality, update frequency, licensing/permission constraints, survivorship/revision issues and cost. Never infer unavailable data.

## 9. Taxonomy maintenance and cross-reference rules

- Keep A–X as an inventory during the transition; do not silently delete existing entries.
- Separate mechanism, school/terminology, indicator, setup, signal, filter, execution technique, risk method, strategy and portfolio method.
- Create a maintained alias and cross-reference index.
- Consolidate duplicate seasonality/session/calendar entries while preserving their distinct use cases.
- Link concepts appearing in multiple layers rather than duplicating inconsistent definitions.
- Tag each entry with instrument, venue, timeframe, required data, feasibility, lifecycle and evidence class.
- Keep an explicit extension area for new and AMI-discovered knowledge.
- Do not let the named catalogue become a ceiling on AMI's discovery capability.

## 10. Evidence, uncertainty and language standards

Use a clear evidence ladder:

- Hypothesis / conceptual description.
- Observable definition.
- Descriptive statistics.
- In-sample exploratory result.
- Out-of-sample result.
- Paper/shadow observation.
- Prospective forward evidence.
- Approved operational capability.

These states must not be conflated. Record null expectations, baseline comparisons, sample sizes, uncertainty, costs, selection history and failure modes where relevant.

Use neutral observable descriptions. For example, an apparent liquidity sweep is a price event; it does not prove a deliberate stop hunt. GEX is an estimate; it does not prove dealer intent. A harmonic completion is a geometric pattern; it does not prove a reversal.

## 11. Proposed amendment register and priorities

| ID | Priority | Proposed amendment | Acceptance requirement |
|---|---|---|---|
| MK-01 | Critical | Add market participants, incentives, venue and instrument mechanics | Dedicated sections distinguish exchange, broker, CFD and other instrument environments |
| MK-02 | Critical | Add trade and position management | Full trade lifecycle, management methods, invalidation and unsafe recovery patterns represented |
| MK-03 | High | Add measurable regimes and condition suitability | Regime taxonomy, observable inputs, transitions and condition-to-strategy matrix specified |
| MK-04 | High | Add risk/account-protection knowledge | Complete risk domain; existing code audit required before proposing implementation |
| MK-05 | High | Add execution, costs and operational constraints | Cost anatomy, order/fill assumptions, market hours and broker/venue restrictions represented |
| MK-06 | High | Add strategy monitoring and lifecycle | Decay, uncertainty, pause, review, improve, replace and retire covered |
| MK-07 | High | Add scanner and news intelligence | Coverage, ranking, alert lifecycle, source/time integrity and event interpretation covered |
| MK-08 | High | Add data feasibility tags | Every entry states required data and feasibility/limitations |
| MK-09 | High | Add VWAP and anchored VWAP | Variants, use cases, data requirements and execution benchmark represented |
| MK-10 | High | Expand options/GEX intelligence | Greeks, gamma estimates, positioning caveats, expiry and data assumptions represented |
| MK-11 | High | Add harmonic-analysis family | Named patterns, ratio/pivot rules, completion, invalidation and hindsight controls represented |
| MK-12 | High | Expand RSI and momentum indicators | RSI variants and wider indicator family represented as tools, not automatic strategies |
| MK-13 | Medium | Add classical technical-analysis schools | Wyckoff, Dow, Elliott, Gann, Ichimoku, candles and related methods indexed with aliases |
| MK-14 | Medium | Expand econometrics and signal processing | GARCH/HAR-RV, OU, Kalman, Hurst, variance ratio, entropy and related methods catalogued |
| MK-15 | Medium | Add alternative bars and data representations | Volume/dollar/imbalance/range/Renko and caveats described |
| MK-16 | Medium | Add systematic factors and risk premia | Value, quality, size, low-volatility, momentum, carry, crowding and factor timing represented |
| MK-17 | Medium | Expand specialist market coverage | Digital assets, rates, credit and volatility products tagged by data/venue feasibility |
| MK-18 | Medium | Add portfolio and advanced risk methods | CVaR, HRP, robust allocation, correlated exposure and margin-aware sizing indexed |
| MK-19 | Medium | Add alias and cross-reference index | Duplicate names, related concepts and canonical entries traceable |
| MK-20 | Medium | Add candidate similarity and deduplication | Signal correlation, event overlap, parameter distance and behavioural similarity represented |
| MK-21 | Medium | Add evidence-class ladder and null expectations | Consistent evidence labels and baseline/null requirements defined |
| MK-22 | Medium | Reconcile session/calendar family overlap | Session effects and multi-day calendar effects are distinct but cross-referenced |
| MK-23 | High | Add master-plan capability coverage matrix | Each of the ten master-plan capabilities maps to catalogue sections and gaps |

Priorities indicate catalogue importance, not permission to research or implement.

## 12. Master-plan capability traceability

| Master-plan capability | Catalogue support required | v0.1 assessment |
|---|---|---|
| 1. Market data and operational foundations | Layer 1; data feasibility | Partial / insufficiently explicit |
| 2. Market intelligence | Layer 2; regimes and behaviour | Broad inventory, needs coherent domain |
| 3. Market scanners | Layer 6; scanning and coverage | Insufficiently explicit |
| 4. News and event intelligence | Layer 2 and Layer 6 | Mentioned, needs dedicated domain |
| 5. Strategy discovery and adaptation | Layer 3 and Layer 6 | Present conceptually, needs lifecycle and conditional suitability |
| 6. Trading intelligence and opportunity selection | Layers 2, 3 and 6 | Needs explicit condition/ranking/coverage model |
| 7. Trade management | Layer 4 | Major gap |
| 8. Risk and account protection | Layer 5 | Major gap; existing implementation audit first |
| 9. Learning and performance improvement | Layer 6 | Present conceptually, needs existing-loop integration and monitoring lifecycle |
| 10. Controlled validation and execution readiness | Layers 1, 4, 5 and 6 | Evidence principles exist; data, risk and operational links need strengthening |

## 13. Owner decisions still required

The following must not be silently decided by an AI contributor:

1. Approve the six-layer architecture or request changes.
2. Approve the proposed amendment scope and priority order.
3. Decide whether all named specialist families remain in v0.2 or some are indexed for later expansion.
4. Confirm the initial instrument universe to which feasibility tags should be applied.
5. Confirm whether v0.2 should retain the A–X family labels as primary headings during transition or move directly to the six-layer structure with A–X as a cross-reference.
6. Confirm the treatment of any prohibited or legally/contractually restricted practices: catalogue them for recognition and rejection, not use.
7. Resolve reviewer master-plan commit discrepancy by recording the exact branch HEAD each reviewer actually used. Claude reported `1027d4e8…`; GLM reported `4662a99c…` and referenced a file last-modified commit `7deba6b`. ChatGPT verified the master-plan file content and blob SHA above but did not claim a branch commit SHA. A blob SHA is not a commit SHA.

## 14. Acceptance criteria for catalogue v0.2

The revised catalogue is ready for owner review when:

- It retains the expandable AMI knowledge principle.
- It maps cleanly to all ten master-plan capabilities.
- It has the six knowledge layers or an owner-approved equivalent.
- It explicitly includes VWAP, GEX, harmonics and RSI as detailed in Section 5.
- It has foundational market/instrument/data/cost knowledge.
- It has dedicated trade-management and risk/account-protection domains.
- It includes market regimes, conditional suitability and transition states.
- It explicitly covers scanners, news intelligence and opportunity coverage.
- Every entry has data requirements and feasibility limitations.
- It includes strategy lifecycle, monitoring, decay and retirement.
- It separates facts, hypotheses, tools, setups, strategies and evidence.
- It includes aliases/cross-references and an AMI-discovered extension mechanism.
- It records unresolved owner decisions and does not silently convert recommendations into approvals.
- It does not claim that any model is profitable, tested, implemented or approved merely because it appears in the catalogue.

## 15. Authority boundaries and next steps

This document authorises no:
- code changes in `bot-contest` or any other repository;
- new research campaign, backtest, candidate search or experiment;
- data collection, refresh, provider connection or paid subscription;
- broker access, order placement or trading;
- strategy activation, promotion or deployment;
- change to repository protections, default branches or workflows.

After owner approval of the scope, the next documentation step is to produce catalogue v0.2 in `ami-analysis-skills`, preserve traceability to v0.1 and this amendment specification, and independently verify the revised document. The existing risk-management work audit is a separate required task before proposing new risk implementation. The existing AMI learning loop must be inspected before any extension is designed. Formal AMI philosophy remains deferred until the other core capabilities have been built.

**Final governing principle:** AMI must learn the market broadly, search actively for opportunities every trading day, recognise when conditions suit or do not suit its approaches, manage complete trades and protect its account. The catalogue organises the knowledge needed for that system; it must never limit what AMI can discover.
