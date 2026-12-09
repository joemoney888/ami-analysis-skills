# AMI architecture — intended trading management system

**AMI = Artificial Money Intelligence.** This architecture describes the intended automated trading management system. Research, analytics and evidence controls support the system; they are not its purpose.

The architecture is capability-based. Components may be developed in stages, but information and authority must pass through explicit data-quality, evidence, decision and risk boundaries. Nothing in this document authorises broker access, order placement or live trading.

| Layer | Responsibility | Intended outcome | Current position |
|---|---|---|---|
| 1. Market data and operational foundations | Instruments, bars/quotes, sessions, timestamps, costs, data quality, provenance, freshness and system health | Trustworthy, time-correct inputs | Partly built in separate `bot-contest` work; verify live state |
| 2. Market intelligence | Price behaviour, market structure, trends, ranges, volatility, support/resistance, breakouts, false breaks, retests and transitions | Understand what markets are doing | Not a validated operational capability |
| 3. Scanning and context intelligence | Broad market scanners, instrument/timeframe coverage, news and economic events | Find developing activity and explain why it matters | Not started; approved news/calendar sources not established |
| 4. Strategy discovery and registry | Strategy hypotheses, rule definitions, discovery, evaluation, versioning, suitability and lifecycle | Find alternatives when current rules do not fit | Not started as an operational capability |
| 5. Trading intelligence and opportunity selection | Compare opportunities, strategy fit, expected reward/risk, conflicts and decision explanations | Select appropriate actions across the available universe | Not started |
| 6. Trade and risk management | Entry, sizing, stops, targets, monitoring, adjustment, exit, exposure and account safeguards | Manage the complete position lifecycle and protect capital | Not started as an integrated operational system |
| 7. Learning and performance | Decision/trade records, attribution, strategy monitoring, diagnostics and controlled improvement | Identify strengths, weaknesses and adaptation needs | Not started as a complete capability |
| 8. Validation and execution boundary | Unit/integration/simulation/paper validation, permission checks, explicit owner approval and broker boundary | Demonstrate readiness without accidental execution | Execution not authorised; no live capability assumed |

## Repository and development-skill relationship

AMI is developed across two coordinated repositories:

- `ami-analysis-skills`: master plan, architecture, governance, specifications and the specialist AI skills used to guide analysis and software development.
- `bot-contest`: the trading-system codebase, including trading rules, strategy implementation, research/evidence components and tests.

A specialist trading-rule development skill belongs in `ami-analysis-skills` and is intended to guide authorised AI contributors in creating or modifying trading-rule code in `bot-contest`. It should understand existing interfaces, define the rule precisely, implement changes in the correct component, add tests and produce a traceable report.

This is a controlled development relationship, not unrestricted autonomous write access. The skill does not grant implementation permission, approve a strategy, activate a rule, merge code or authorise broker execution. Each of those actions remains subject to its own explicit approval boundary. The skill must use an approved working branch and report the exact repository, branch, commit, files, tests and evidence.

## Core operating loop

1. Observe approved market data and verify its quality and timing.
2. Scan the available market universe and relevant timeframes.
3. Interpret price behaviour, market structure, news and scheduled events.
4. Generate and compare candidate opportunities from suitable strategies.
5. If existing strategies do not fit, identify the coverage gap and use the separately governed strategy-discovery process to investigate alternatives.
6. Evaluate each candidate against evidence, costs, reward/risk, portfolio exposure and owner-approved limits.
7. Pass an eligible decision to the trade-management component.
8. Manage an authorised position through entry, monitoring, adjustment and exit.
9. Record the decision, evidence, execution assumptions/results and outcome.
10. Monitor performance and identify where strategy or system improvement is needed.

The daily operating ambition is to search actively and seek suitable market participation every trading day. A lack of output from one strategy is not proof that no opportunity exists. An unexplained no-trade day is a diagnostic signal. Genuine data, account, operational or risk blocks must nevertheless stop unsafe actions and be reported distinctly. No trade is forced and no safety control is bypassed.

## Authority boundaries

Keep these distinct:
- observation and scanning;
- research and strategy discovery;
- recommendation and opportunity ranking;
- risk approval;
- explicit owner authorisation;
- broker execution.

A scanner alert is not a trade instruction. A research result is not strategy approval. A risk PASS is not owner authorisation. A recommendation is not an order. No module may bypass the execution boundary.

## Cross-cutting requirements

- Every decision uses only information knowable at its decision time.
- Incomplete bars are not treated as completed observations.
- Stale, missing, contradictory or unverified critical data is surfaced and handled safely.
- News records distinguish source, publication/event time, relevance and confirmed versus speculative information.
- Strategy versions, rule changes, candidate evaluations and approvals are traceable.
- Costs are measured, modelled or assumed explicitly; never blur the categories.
- Portfolio risk includes overlapping positions and correlated exposure.
- All consequential decisions and trade lifecycle events are recorded.
- New strategy candidates do not receive trading authority simply because they were discovered or backtested.
- Research and validation must avoid leakage, hindsight selection and unrecorded repeated testing.

## Philosophy

The formal AMI philosophy is deliberately deferred until the other core capabilities have been built. When developed, it will guide the whole system; it is not a prerequisite for beginning the technical foundations.
