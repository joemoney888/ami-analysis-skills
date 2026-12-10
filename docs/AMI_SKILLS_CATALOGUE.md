# AMI skills and capability catalogue

**AMI = Artificial Money Intelligence**, an intended automated trading management system. This catalogue describes capabilities AMI needs. A design is not an implementation; implementation is not validation; validation is not trading authorisation.

Status words follow [the master plan](AMI_MASTER_PLAN.md). A module is IMPLEMENTED only when code exists and has been run. Each capability must have explicit inputs, outputs, dependencies, evidence requirements, tests and failure behaviour.

## Existing analysis skills (asset, timeframes, sentiment, correlations)

- **Status:** IMPLEMENTED (early version here; corrected version with 70 tests was reported in `bot-contest`, unmerged at the last recorded check). Descriptive only.
- **Purpose:** Describe one instrument or compare timeframes; normalise an explicit sentiment payload; correlate returns.
- **Inputs:** Bars (timestamp_ms, o, h, l, c, v); no data fetching.
- **Outputs:** JSON dictionaries with explicit missing-data reasons.
- **Dependencies:** Local bar files.
- **Evidence:** Any claim of usefulness needs separate out-of-sample evidence.
- **Must not:** Imply an edge, call a broker, fetch data or fill forward.

## A. Market opportunity scanner

- **Status:** NOT STARTED.
- **Purpose:** Scan the approved market universe and rank instruments/setups that deserve closer analysis; explain every inclusion and exclusion.
- **Inputs:** Fresh approved bars/quotes, instrument metadata, volume/tick activity and volatility measures.
- **Outputs:** Ranked candidates, detected activity, reasons, timeframe and data-quality flags.
- **Dependencies:** Market data foundations and market intelligence.
- **Evidence:** Out-of-sample evidence that ranking adds information beyond random or simple baselines.
- **Tests:** Calculation tests; missing/stale data; incomplete bars; truncation/no-look-ahead; universe coverage; duplicate alerts; explanation for inclusion/exclusion.
- **Failure behaviour:** Explicitly report unavailable instruments or data. Never silently shrink the universe.
- **Must not:** Treat an alert as a trade signal or place an order.

## B. News and event intelligence

- **Status:** NOT STARTED; no news/calendar provider is approved or held.
- **Purpose:** Monitor relevant financial news, economic releases, central-bank events and scheduled market events; assess which instruments may be affected.
- **Inputs:** Owner-approved news/calendar sources, source identity and reliability, publication time, event time, affected instruments and event metadata.
- **Outputs:** Time-stamped event records, relevance and impact assessments, confirmed/estimated/speculative labels, source-quality flags and links to affected markets.
- **Dependencies:** Data foundations; owner approval for every new provider or collection.
- **Evidence:** Validate timestamps, source reliability, relevance and any claimed relationship to market behaviour.
- **Tests:** Source attribution; publication/event-time distinction; timezone/DST; late corrections; duplicate stories; confirmed versus speculative separation; no future information in historical states.
- **Failure behaviour:** Unknown source or event time is explicitly unknown; no invented certainty.
- **Must not:** Present speculation as fact or automatically trigger a trade.

## C. Market state and price-behaviour intelligence

- **Status:** NOT STARTED as a validated operational capability. Regime-recognition research has not been approved or run.
- **Purpose:** Describe how a market is behaving, including trend, range, volatility expansion/contraction, support/resistance, channels, breakout, false breakout, retest, reversal and structural transition.
- **Inputs:** Completed bars and approved market data, using only information available at the time.
- **Outputs:** State/setup observations with confidence/uncertainty, developing-versus-confirmed label, evidence and invalidation conditions.
- **Dependencies:** Market data foundations and freshness checks.
- **Evidence:** Pre-registered, causal evaluation that states can be identified in real time and persist long enough to inform decisions.
- **Tests:** Calculations; missing/stale data; incomplete bars; truncation/no-look-ahead; time alignment; transition and invalidation cases.
- **Failure behaviour:** Return unknown/uncertain rather than invent a state.
- **Must not:** Define market states by where a strategy made money or confirm a state from incomplete information.

## D. Strategy discovery and adaptation

- **Status:** NOT STARTED as an operational capability; core AMI requirement.
- **Purpose:** Discover and evaluate alternative trading strategies when current strategies do not fit the market. Expand strategy coverage rather than allowing one strategy family to define the limits of AMI.
- **Inputs:** Market-state and scanner outputs, approved historical/forward data, strategy registry, candidate hypotheses, instrument/timeframe definitions, costs and risk constraints.
- **Outputs:** Versioned strategy candidates with explicit market hypothesis, entry/exit rules, intended conditions, costs, risks, evidence, limitations and lifecycle status.
- **Responsibilities:** Detect strategy coverage gaps; propose alternative approaches/rule combinations; evaluate against baselines; compare candidates; record decisions; monitor deterioration; recommend improvement, replacement, pause or retirement.
- **Dependencies:** Data/evidence foundations, market intelligence, scanner coverage, research governance and independent risk controls.
- **Evidence:** Candidate evaluation must be causal and leakage-controlled, account for multiple testing and realistic costs, and use appropriate out-of-sample/forward evidence. No candidate is promoted solely because it performed well in the data used to discover it.
- **Tests:** Reproducibility; candidate/version traceability; no holdout selection; cost sensitivity; duplicate/similar candidate accounting; failed/negative candidate retention; promotion/retirement gates; no automatic deployment.
- **Failure behaviour:** Mark insufficient evidence or no suitable candidate; state exactly what was searched and why a candidate did not qualify.
- **Must not:** Change active trading rules, bypass risk controls, or deploy a newly discovered strategy without explicit approval.

## E. Trading intelligence and opportunity selection

- **Status:** NOT STARTED.
- **Purpose:** Compare opportunities across the approved universe and strategy set, rank them and produce an explainable action proposal.
- **Inputs:** Scanner candidates, market context, eligible strategies, costs, current positions and owner-approved risk policy.
- **Outputs:** Ranked opportunities, expected reward/risk assumptions, conflicts, reasons, uncertainty and proposed action.
- **Dependencies:** A-D and risk/account state.
- **Evidence:** Out-of-sample and paper evaluation against simple baselines; decision quality and missed-opportunity diagnostics.
- **Tests:** Ranking determinism; conflicting signals; duplicate opportunities; stale inputs; incomplete portfolio state; explainability; no-look-ahead.
- **Failure behaviour:** Explicitly report why no candidate qualified and distinguish strategy coverage gaps from safety blocks.
- **Must not:** Convert a ranking into an order or bypass risk approval.

## F. Trade management

- **Status:** NOT STARTED as an integrated operational capability.
- **Purpose:** Manage the full lifecycle of an authorised trade from entry to final exit.
- **Inputs:** Approved trade decision, instrument contract details, account/position state, approved risk policy, live authorised market data.
- **Outputs:** Entry/exit instructions for an authorised execution boundary, position state, stop/target status, adjustments, reason codes and complete audit trail.
- **Dependencies:** Trading intelligence, risk gate, verified instrument/broker specifications and explicit execution authorisation.
- **Evidence:** Isolated simulation and paper tests covering normal, adverse, partial, delayed and failed-operation scenarios.
- **Tests:** Entry/exit state machine; position sizing arithmetic; stop/target handling; gaps/slippage assumptions; reconnect/restart; duplicate-order prevention; partial fills; rejected orders; idempotency; audit completeness.
- **Failure behaviour:** Fail safely, preserve position truth and raise an actionable alert.
- **Must not:** Connect to a broker or place/modify/cancel orders before explicit approval.

## G. Risk and account protection

- **Status:** NOT STARTED as an integrated capability; any existing paper design remains design-only until verified.
- **Purpose:** Independently assess proposed trades and portfolio exposure; protect capital and enforce owner-approved constraints.
- **Inputs:** Proposed action, account equity, open positions, instrument specifications, costs, correlations and owner-approved limits.
- **Outputs:** PASS, BLOCK or INSUFFICIENT-EVIDENCE with every check and reason recorded; per-trade and aggregate exposure reports.
- **Dependencies:** Verified data, trade proposals, position state and explicit owner-approved policy.
- **Evidence:** Isolated simulations, stress cases and independent review. All limits and sizing policies require owner approval.
- **Tests:** Unset limit blocks; stale/missing data blocks; arithmetic with known answers; correlated/overlapping exposure; loss-limit boundary; restart/recovery; every rejection path.
- **Failure behaviour:** Fail closed on missing policy or critical data; distinguish safety block from strategy failure.
- **Must not:** Invent limits, activate allocations or place orders.

## H. Learning and performance evaluation

- **Status:** NOT STARTED as a complete operational capability.
- **Purpose:** Evaluate decisions, strategies and trade management over time; identify deterioration, missed opportunities and areas for improvement.
- **Inputs:** Immutable decision/trade records, strategy versions, market context, costs and outcome data.
- **Outputs:** Performance attribution, diagnostic reports, strategy health indicators and documented improvement proposals.
- **Dependencies:** Evidence ledger, trade management, strategy registry and reliable costs.
- **Evidence:** Reproducible analysis with selection bias and multiple testing controlled.
- **Tests:** Ledger replay; attribution reconciliation; missing/censored trade handling; strategy-version linkage; no silent record rewriting.
- **Failure behaviour:** Mark unknown or incomplete outcomes; never convert missing evidence into a success.
- **Must not:** Rewrite historical evidence or autonomously change active strategies.

## I. Alerts and operational monitoring

- **Status:** NOT STARTED.
- **Purpose:** Notify about opportunity changes, strategy coverage gaps, risk warnings, data problems and system failures with clear reasons.
- **Inputs:** Market states, scanners, news/events, freshness, risk outputs and system health.
- **Outputs:** Deduplicated alerts with severity, source, timestamp and reason.
- **Dependencies:** Relevant upstream capabilities.
- **Tests:** No alert without a reason; deduplication; severity; outage/recovery; alert storm handling.
- **Must not:** Treat an alert as an order or act on it without the required decision and authority.

## J. Validation and execution boundary

- **Status:** NOT STARTED; execution is NOT AUTHORISED.
- **Purpose:** Keep research, recommendation, risk approval, owner authorisation and broker execution separate.
- **Outputs:** Evidence of readiness, explicit permission checks and auditable boundary behaviour.
- **Tests:** No path reaches a broker without authorisation; permission revocation; stale state; duplicate request; kill/stop path; no hidden autonomous execution.
- **Must not:** Enable live or autonomous trading without a separate formal owner decision.

## K. Trading-rule code-development skill

- **Status:** APPROVED AS AN ARCHITECTURAL REQUIREMENT; skill implementation NOT STARTED.
- **Location:** `ami-analysis-skills`.
- **Target code repository:** `AMI` (`joemoney888/AMI`).
- **Purpose:** Guide an authorised AI contributor through designing, implementing, testing and documenting new trading rules or controlled changes to existing rules in the dedicated AMI application codebase.
- **Inputs:** Canonical AMI master plan; relevant governance and specifications; current `AMI` architecture and interfaces; an explicitly authorised task; rule hypothesis and requirements; applicable evidence and risk constraints. `bot-contest` may be consulted as a separately identified source repository when the task authorises that review.
- **Outputs:** A documented rule proposal; code changes on an approved AMI working branch when authorised; corresponding tests; traceable rule/version metadata; a report of changed files, commits, test results, evidence, limitations and outstanding risks.
- **Workflow:** Understand existing AMI code; define the rule's market hypothesis and conditions; specify entry, exit, invalidation, costs and risk assumptions; implement in the correct AMI component; add/update tests; run only authorised checks; report results for independent review.
- **Dependencies:** Master plan and governance; AMI repository access; existing AMI interfaces; implementation authorisation; test/evidence standards.
- **Tests:** Correct rule logic; boundary and invalidation cases; missing/stale inputs; no-look-ahead; cost/risk assumptions; regression protection; reproducibility; no unintended activation or execution.
- **Failure behaviour:** Stop and report missing interfaces, conflicting architecture, insufficient requirements, failed tests or absent authorisation. Do not create a parallel implementation merely to work around a conflict.
- **Must not:** Treat the skill as permission to write code; write to `AMI` without explicit task-specific authorisation; modify `bot-contest` unless separately and explicitly authorised; commit to protected/default branches; silently promote or activate a rule; bypass evidence, risk, integration or execution gates.
- **Important distinction:** This is a development-time AI skill, not a runtime AMI strategy or an autonomous trading capability.

## Deferred: AMI philosophy

- **Status:** DEFERRED until the other core capabilities have been built.
- **Purpose:** Define AMI's guiding beliefs and principles about markets, opportunity, risk, capital, adaptation, learning and decision-making.
- **Must not:** Delay the core technical build or be treated as already agreed/implemented.

## Catalogue maintenance

Every LLM report and every implementation proposal must identify the capability letter, current status, dependencies, acceptance tests, evidence required and owner approvals. Update this catalogue only through an authorised documentation change. A status change must cite the code, tests or evidence that justifies it.
