# AMI Sequenced Implementation Plan

**Status:** Proposed sequence — documentation/design only; no implementation authority  
**Prepared:** 10 December 2026  
**Canonical authority:** `docs/AMI_MASTER_PLAN.md`, branch `ami-master-plan-skills-integration`, commit `2b7c0f77ce331a06e11590ae0907197bbe9fb86b`.  
**Inputs:** [AMI Capability Reconciliation Map](AMI_CAPABILITY_RECONCILIATION_MAP.md) and [AMI File/Function-Level Capability Traceability Matrix](AMI_FILE_FUNCTION_TRACEABILITY_MATRIX.md).

This document translates the existing master roadmap and source trace into a dependency-aware order of work. It does not replace the master plan, change its phase definitions or authorise implementation, research, tests, data collection, configuration changes, broker access or trading.

## 1. Sequencing principles

1. **Build AMI as one trading management system.** Research, market knowledge, scanners, news, strategy discovery, evidence and AI skills serve the trading system; they are not separate end products.
2. **Build in the dedicated AMI repository; preserve before adapting.** Implement AMI in `joemoney888/AMI`. Treat existing contest code and Stage 2A evidence work as source material for read-only assessment and selective, approved adaptation—not as AMI's target codebase. Do not duplicate sound foundations or copy the contest system wholesale.
3. **Market understanding comes before strategy selection.** The Goldilocks process is a hard dependency: recognise market conditions using decision-time information, then assess strategy suitability, compare candidates and select or abstain.
4. **Coverage is explicit.** AMI should seek opportunities across the approved initial universe, not manufacture trades. A no-trade outcome must explain whether no setup qualified, coverage was incomplete, data was unavailable, or a safety gate blocked action.
5. **Separate design, implementation, testing, evidence, approval and operation.** Completion of one does not imply the next.
6. **Keep the external Day Trader Skill as a selective reference.** Retain the useful capability ideas in the reconciliation map; implement AMI-native designs and preserve MIT notices/provenance if any source code is reused.
7. **No hindsight or false confidence.** All decisions must be causal and timestamped. Confidence, validation and strategy approval require predeclared methods and evidence.
8. **Respect the master plan's permission boundaries.** Every gated activity requires the specific owner approval described in the master plan and governance document.

## 2. Recommended order at a glance

| Order | Work package | Master-plan phase(s) | Dependency / outcome |
|---:|---|---|---|
| 0 | AMI repository foundation and source reconciliation | Phase 0 | Establish the AMI implementation baseline and identify what can safely be adapted |
| 1 | Data, instrument, venue and operational foundations | Phases 0–1 | Trustworthy, time-correct, cost-aware inputs and coverage reporting |
| 2 | Market behaviour and Goldilocks intelligence | Phase 2 | A causal description of market conditions before strategy selection |
| 3 | Broad market scanner and coverage diagnostics | Phase 3 | Find and explain developing activity across the approved universe |
| 4 | News and economic-event intelligence | Phase 4 | Add timestamped, source-aware context without hindsight |
| 5 | Strategy registry, discovery and suitability lifecycle | Phase 5 | Know what strategies exist, when they fit and how alternatives are assessed |
| 6 | Trading intelligence and opportunity selection | Phase 6 | Compare opportunities, rank them transparently and decide or abstain |
| 7 | Integrated trade management and independent risk protection | Phase 7 | Manage authorised positions safely through their full lifecycle |
| 8 | Learning, performance diagnostics and controlled paper operation | Phase 8 | Learn from forecasts, decisions, market paths and actual outcomes |
| 9 | Execution-readiness assessment | Phase 9 | Independently assess readiness; no execution permission implied |
| 10 | Formal AMI philosophy | Phase 10 | Deferred guiding layer after core capabilities have been built |

The order follows the master plan. Work within a package may be split into design, implementation, tests and evidence sub-stages, but later dependent capabilities must not be treated as operational before their prerequisites are satisfied.

## 3. Detailed work packages

### WP-0 — Baseline, evidence preservation and branch integration decision

**Purpose:** Establish the real implementation baseline before building on top of it.

**Repository responsibilities and source foundations**
- `AMI`: dedicated implementation target. The `ami-foundation` branch currently contains only the initial scaffold; no operational trading capability has been migrated.
- `ami-analysis-skills`: canonical plans, architecture, governance, skills and research/evidence documentation.
- `bot-contest/main`: independent demo competition. Its strategy templates/search/backtest/doctor, market-structure primitives, data collector, contest runner, sizing, safety and promotion workflow are contest assets, not AMI modules.
- `bot-contest/ami-stage2-evidence-foundation`: source candidate for selective adaptation of the append-only hash-chained ledger, causal features, freshness classification, spread provenance and paper-trade reconciliation. It is not assumed to be integrated into AMI.
- `bot-contest/safety/freshness-and-stop-gates`: source candidate for separate review of safety concepts; do not port its global all-fresh blocking behaviour unchanged.

**Work sequence**
1. Re-fetch the live AMI branch and exact source branch heads/paths; the existing trace is a dated snapshot.
2. Build a branch-by-branch file/function inventory and identify overlap, divergence and dependencies.
3. Review the Stage 2A evidence foundation and safety branch for integration compatibility, including tests and documented limitations.
4. Define the AMI destination architecture and recommend selective port, adaptation or reimplementation decisions for each source component, with dependencies, risks, provenance and rollback considerations.
5. Map all existing work to the master-plan phases and mark implemented, partial, missing, blocked or awaiting approval.
6. Keep the demo contest's existing purpose separate from AMI approval; do not alter its workflow as part of this package.

**Exit criteria**
- Every retained foundation has an exact repository, branch, commit and file/function reference.
- Branch-specific features are not misreported as present on main.
- Evidence provenance and existing limitations are preserved.
- An owner-approved integration decision exists before any branch integration or code change.

**Gate:** Read-only inspection and documentation only until a separate integration/code task is explicitly authorised.

### WP-1 — Data, instrument, venue and operational foundations

**Purpose:** Give every later capability a trustworthy understanding of what data it has, what it represents and whether it is usable.

**Initial universe:** NAS100, US500, US30, XAUUSD, GBPUSD, EURUSD and WTI. This is the approved knowledge/scanning scope, not automatic venue or execution permission.

**Design/build order**
1. Canonical instrument identity and mapping: AMI name, vendor symbol, venue, product type, contract specification and timezone/session scope.
2. Source registry: provider, data type, licensing/permission status, update cadence, timestamp semantics, historical coverage and measured/modelled status.
3. Time model: UTC storage, venue-local interpretation, DST, holidays, early closes, maintenance windows and product-specific trading sessions.
4. Data-quality service: missing, stale, delayed, incomplete, contradictory and out-of-order data; explicit unknown state and reason codes.
5. Cost and execution assumptions: bid/ask, spread, slippage, commission, financing/swap, contract size, tick value, minimum/step size and other instrument mechanics. Distinguish measured from estimated/modelled values.
6. Coverage/health reporting: per instrument and timeframe, show expected versus available data and any blocked decision scope. Do not silently drop unavailable instruments.
7. Operational logging and monitoring: source health, last successful update, clock alignment and failures.

**Preserve/integrate:** Existing cTrader inventory/collector, Alpha Vantage daily context, separate Tradytics GEX records and Stage 2A spread/freshness evidence. No new provider, subscription, collection or refresh without owner approval.

**Exit criteria**
- Each approved instrument has a documented identity and product/venue mapping or an explicit unresolved status.
- Every input has an as-of/knowable timestamp and provenance.
- Freshness and completeness decisions are deterministic and testable.
- Costs and contract mechanics are either evidenced or explicitly unknown; unknown critical values block the affected decision.
- Coverage reports identify every instrument/timeframe gap.
- Historical bid-only data and snapshot-spread limitations remain visible.

**Gate:** Provider approval and any new collection/refresh are separate owner decisions. Do not open M5 research; it remains closed.

### WP-2 — Market behaviour and Goldilocks intelligence

**Purpose:** Build the first decision layer: understand what each market is doing before asking which strategy should trade it.

**Design/build order**
1. Define a shared causal feature contract using completed bars and decision-time inputs.
2. Reconcile duplicate EMA/ATR/RSI calculations and semantics; do not create a second inconsistent indicator library.
3. Define market-structure primitives: trend, rising/falling/horizontal channels, range, volatility expansion/contraction, support/resistance, breakout, false breakout, retest, reversal and structural transition.
4. Define support/resistance provenance: calculation method, level, timeframe, observation time, confirmation status, strength/uncertainty and invalidation.
5. Define market-state output: instrument, timeframe, as-of time, state labels, evidence, uncertainty, developing/confirmed status and invalidation.
6. Define Goldilocks strategy-fit contract: each strategy declares intended, unsuitable and unknown/unvalidated conditions and required evidence.
7. Define selector behaviour: compare current conditions with strategy requirements; explain suitability/mismatch; select the best eligible strategy or abstain.
8. Define diagnostic categories: market-recognition error, strategy-selection error, strategy failure within claimed conditions, and insufficient evidence.
9. Define state transitions and reassessment triggers so a strategy can become unsuitable as conditions change.

**Preserve/integrate:** Stage 2A causal features, main-branch swing pivots, broken levels and profile/value-area primitives. Clearly label tick-volume proxies; do not describe them as exchange volume or order flow. GEX is optional/context-specific and must not be assumed available across the universe.

**External ideas:** Completed-bar discipline and explicit setup definitions from Day Trader Skill may inform the design. Rebuild as shared AMI services, not copied US-equity-only rules.

**Exit criteria**
- Market-state outputs are reproducible from the data available at the recorded decision time.
- Truncation tests show no future-data leakage.
- Unknown/ambiguous states remain unknown rather than being forced into a label.
- Strategy suitability is evaluated only after market recognition.
- Selector abstains when market state, strategy conditions or evidence are insufficient.
- Diagnostics can distinguish recognition, selection and within-condition strategy errors.

**Gate:** No new regime study, candidate search or confirmatory research without pre-registration and explicit approval. Passing unit tests alone does not validate state recognition.

### WP-3 — Broad market scanner and coverage diagnostics

**Purpose:** Search the approved markets and timeframes for developing activity, without treating a scanner alert as a trade.

**Design/build order**
1. Specify the scan schedule and instrument/timeframe coverage using approved data only.
2. Define setup/activity detectors that consume WP-1 data-quality outputs and WP-2 market-state outputs.
3. Define include/exclude reasons, data-quality status and confidence/uncertainty.
4. Define duplicate suppression, alert identity, update and expiry rules.
5. Ensure scanner output includes both opportunities and coverage gaps.
6. Produce a no-trade explanation that separates: no qualifying setup; market not covered; missing/stale data; no suitable strategy; and safety/operational block.
7. Evaluate whether scanner rankings add information beyond simple baselines under a separately approved evaluation plan.

**External ideas:** Broad universe scanning, setup classification, transparent inclusion/exclusion and stale-data refusal from `trader-scanner`.

**Exit criteria**
- Every instrument in the approved universe is accounted for on every configured scan cycle, including unavailable instruments.
- Every detected activity has an evidence trail and a reason for inclusion.
- Every exclusion has a reason.
- Duplicate alerts and expiry are deterministic.
- Scanner output cannot directly place an order or bypass strategy suitability/risk.
- A no-trade report distinguishes opportunity absence from capability/coverage failure.

**Gate:** Building a scanner prototype requires an authorised implementation task. Any new scan data collection or performance experiment requires separate approval.

### WP-4 — News and economic-event intelligence

**Purpose:** Add time-correct external context and scheduled-event awareness to market understanding and opportunity evaluation.

**Design/build order**
1. Define source approval and source reliability metadata before connecting any provider.
2. Define a canonical event/news record with source, publication time, event time, revision time, affected instruments, relevance, confidence and provenance.
3. Separate confirmed facts, official estimates, analyst estimates and speculation.
4. Define instrument/asset-class impact mapping for the seven-instrument initial universe.
5. Handle duplicates, late publication, corrections, cancellations and conflicting sources.
6. Define event windows using instrument-specific calendars and timezone rules from WP-1.
7. Integrate news context into market-state/scanner/opportunity records without allowing a headline alone to trigger a trade.
8. Define point-in-time historical availability rules to prevent hindsight leakage.

**External ideas:** Source attribution, RSS/filing parsing, event tagging, deduplication and structured analyst outputs from Day Trader Skill. US-equity SEC/earnings workflows are not automatically applicable to FX, CFDs, indices, gold or WTI.

**Exit criteria**
- Every item has traceable source and publication/event timestamps.
- Unknown source/time/relevance remains explicitly unknown.
- Corrections and duplicate stories are handled without rewriting historical decision records.
- Historical decisions only see information available at the time.
- Market impact claims are evidence-labelled and do not imply causation without evidence.

**Gate:** No provider connection, subscription, API call or new data collection without explicit owner approval.

### WP-5 — Strategy registry, discovery and adaptation

**Purpose:** Turn existing templates and future candidates into a controlled, market-aware strategy lifecycle.

**Design/build order**
1. Inventory existing strategies/templates and their actual code, parameters, instruments and timeframes.
2. Create a versioned registry: hypothesis, rule definition, intended/unsuitable/unknown conditions, entry/exit, costs, risks, data dependencies, status and provenance.
3. Map each strategy to WP-2 market states and define the evidence required to claim suitability.
4. Record coverage gaps where no available strategy fits a recognised market state.
5. Specify candidate-generation and search registration so every candidate, parameter trial and diagnostic counts toward research multiplicity.
6. Preserve train/validation/holdout separation; prevent repeated selection on the same holdout.
7. Specify cost-aware evaluation, baselines, sensitivity and forward observation.
8. Define lifecycle gates: proposed, under evaluation, rejected, research candidate, forward-observed, eligible for independent review, approved, paused, retired.
9. Monitor strategy fit and performance conditionally; do not invalidate a strategy solely for poor results outside its intended conditions.
10. Require independent approval before any strategy receives trading authority.

**Preserve/integrate:** Existing `research/templates.py`, search, doctor and gate foundations. Existing automated template search is not an operational Goldilocks lifecycle and the contest's automatic technical promotion is not AMI approval.

**External ideas:** Explicit setup taxonomy, entry/exit decomposition, expiry/invalidation, deterministic fixtures and modular skill handoffs.

**Exit criteria**
- Every strategy version has a traceable hypothesis and declared operating conditions.
- Every research trial is registered and reproducible.
- Holdout protection and multiple-testing treatment are defined before confirmatory evaluation.
- Negative and failed candidates remain in the record.
- Strategy status cannot change to approved/deployable solely through automated technical checks.
- Goldilocks suitability is assessed before candidate comparison/selection.

**Gate:** New candidate searches, backtests and research campaigns need explicit owner approval and pre-registration. OD-09 statistical thresholds/method remain open; do not mark a strategy VALIDATED.

### WP-6 — Trading intelligence and opportunity selection

**Purpose:** Compare current opportunities across instruments and eligible strategies, then make an explainable decision or abstain.

**Design/build order**
1. Define the canonical opportunity record and versioned machine-readable handoffs.
2. Combine WP-1 data quality, WP-2 market state, WP-3 scanner activity, WP-4 news/events and WP-5 strategy eligibility.
3. Define duplicate/conflict handling across instruments, timeframes and strategies.
4. Define the owner's ranking scheme (A, B–Z, AA–ZZ) and scoring method before use.
5. Define confidence calibration and uncertainty reporting; no invented percentages.
6. Build a complete conditional plan: direction, entry zone/trigger, stop, targets, R:R assumptions, horizon, expiry, invalidation, support/resistance evidence, relevant indicators/context and execution costs.
7. Preserve an immutable original premarket forecast and append timestamped intraday reassessments.
8. Compare opportunities against portfolio state and approved risk policy.
9. Explain why an opportunity ranked highly, was rejected, or did not qualify.
10. Produce a daily report across the full universe, including no-trade reasons and coverage/safety failures.

**Exit criteria**
- Every opportunity is traceable to decision-time evidence and an eligible strategy.
- Original forecasts cannot be overwritten by later information.
- Reassessments are appended with timestamps and explicit changed facts.
- Ranking and confidence are reproducible and calibrated under an approved method.
- No-trade outcomes explain whether the reason is market conditions, strategy coverage, data/operations or risk.
- Opportunity selection cannot issue an order.

**Gate:** Ranking research/calibration and implementation each require task-specific approval. No trade automation is authorised.

### WP-7 — Integrated trade management and independent risk/account protection

**Purpose:** Manage authorised positions from entry to final reconciliation and protect the account continuously.

**Design/build order**
1. Reconcile existing contest sizing, stop attachment, time exits, account checks and order helpers; preserve demo contest operation.
2. Define AMI position/order state model and broker-state reconciliation contract without connecting a broker.
3. Define position sizing inputs and instrument mechanics; sizing is not itself risk approval.
4. Define independent pre-trade PASS/BLOCK gate with explicit reasons.
5. Define portfolio risk: open risk, unrealised P&L, realised loss, correlated/aggregate exposure, concentration and instrument-specific constraints.
6. Define ongoing risk monitoring and fail-closed behaviour for stale, missing or contradictory critical account/market state.
7. Define stop, multiple targets where justified, break-even, trailing, partial exit, time exit, invalidation and emergency handling.
8. Define alert events separately from order acceptance and confirmed fills.
9. Define recovery/restart and duplicate-action protection.
10. Define separate authority gates for research approval, risk approval, owner authorisation and execution permission.

**Preserve/integrate:** Existing `runner/sizing.py`, `runner/safety.py`, `runner/orders.py`, `runner/bot_run.py` and contest configuration. Do not replace these with the external risk/budget modules. Extend existing mechanisms after source-level reconciliation.

**External ideas:** Independent risk PASS/BLOCK, separate budget calculation, refusal reasons, structured handoffs and event-driven alerts.

**Exit criteria**
- Position and order state reconcile to authoritative account state.
- Total open and correlated exposure are calculated, not inferred from per-bot limits.
- Both realised and unrealised loss are represented.
- Missing critical state blocks the affected action and records why.
- Every adjustment has an auditable reason, timestamp and authority.
- Alerts cannot be mistaken for fills.
- No execution path is enabled by design completion or unit tests.

**Gate:** Setting risk limits, changing trading behaviour/configuration, broker access or any order-capable action requires explicit owner approval. The user's demo contest is not to be disabled or modified by this plan.

### WP-8 — Learning, performance diagnostics and controlled paper operation

**Purpose:** Close the loop between forecasts, decisions, market conditions, strategy fit, execution and outcomes.

**Design/build order**
1. Extend the append-only Stage 2A evidence model to canonical AMI opportunities, forecasts, state assessments, strategy selections and risk decisions.
2. Preserve point-in-time snapshots and immutable original forecasts.
3. Record intraday changes and the exact information available at each decision.
4. Score forecast accuracy separately from hypothetical strategy outcome and actual execution after costs.
5. Capture price-path diagnostics: activation, target/stop sequence, MFE, MAE, timing, expiry and missed/untriggered cases.
6. Attribute errors to market recognition, strategy selection, strategy behaviour within claimed conditions, execution/cost assumptions, data quality or risk controls.
7. Retain all failures, rejected candidates and no-trade days.
8. Define prospective shadow/paper observation only after data, market, scanner, strategy, opportunity, trade and risk foundations are ready.
9. Define daily/weekly system health and performance reports, including coverage and no-trade diagnostics.
10. Permit controlled improvements only through registered changes and approval gates.

**Preserve/integrate:** Stage 2A hash-chained ledger, causal snapshots, freshness and trade reconciliation. Do not replace the evidence foundation or rewrite its history.

**External ideas:** Structured event logs, deterministic offline fixtures and replay/report formats. Do not adopt the external Time Machine's recent-window resampling as an AMI validation method.

**Exit criteria**
- Every decision and forecast is reconstructable from its point-in-time record.
- Forecast accuracy, hypothetical performance and actual execution are separate measures.
- Untriggered opportunities and no-trade days are scored, not discarded.
- Learning diagnoses recognition, selection and strategy errors separately.
- Paper/shadow operation has explicit scope, safeguards, monitoring and owner approval.
- No automatic strategy/rule changes occur from learning outputs.

**Gate:** New data collection, research, backtests, paper-trading behaviour or workflow changes require explicit owner approval.

### WP-9 — Execution-readiness assessment

**Purpose:** Decide whether AMI has enough evidence, controls and operational reliability to justify a separately considered execution decision.

This package is an assessment, not an instruction to connect a broker or trade.

**Required evidence**
- WP-0 to WP-8 exit criteria met and independently reviewed.
- Data provenance, quality, cost and instrument mechanics verified for the proposed scope.
- Market-state recognition and Goldilocks selection evaluated without hindsight.
- Scanner coverage and no-trade reporting demonstrated.
- News/event source and timing limitations understood.
- Strategy evidence satisfies the separately approved OD-09 method and criteria.
- Risk controls cover per-trade, instrument, correlated and aggregate exposure, including unrealised loss.
- Position lifecycle, account-state reconciliation, restart and failure handling assessed.
- Prospective observation and operational monitoring are sufficient for the proposed scope.
- Independent review, rollback and incident procedures documented.

**Exit criteria**
- Written readiness assessment identifies evidence, limitations, unresolved risks and exact scope.
- Every required approval is explicit and separately recorded.
- Any decision to grant execution permission is a new owner decision; this plan grants none.

### WP-10 — Formal AMI philosophy (deferred)

Only after the core capabilities have been built should AMI's formal philosophy be developed. It should express the owner's guiding principles about markets, opportunity, capital, risk, adaptation, learning and decision-making. Preserve already approved principles such as Goldilocks, but do not let philosophy drafting delay the core build or invent new owner decisions.

## 4. Cross-cutting workstreams

These run through the packages above and do not replace the ordered dependencies.

| Workstream | Applies to | Required discipline |
|---|---|---|
| Governance and permissions | All packages | Task-specific approval; no permission inferred from a previous stage |
| Evidence and reproducibility | WP-0 to WP-9 | Provenance, immutable records, deterministic tests, trial registration and no-look-ahead |
| Statistical validation | WP-2, WP-3, WP-5, WP-6, WP-8, WP-9 | OD-09 remains open; no invented thresholds or VALIDATED status |
| AI development skills | All code packages | Skills guide authorised contributors but do not grant write or execution permission |
| Day Trader Skill reference | WP-2 to WP-8 | Selective AMI-native adaptation, clear provenance and MIT notices if code is reused |
| Security and operational reliability | WP-1, WP-4, WP-7 to WP-9 | Secrets protection, least privilege, failure handling, logs, restart/recovery and access boundaries |
| Documentation and traceability | All packages | Exact files, functions, branch, commit, tests actually run and known limitations |

## 5. Critical dependency chain

```text
WP-0 Baseline / branch decision
        |
        v
WP-1 Data, instruments, venue, sessions, quality and costs
        |
        v
WP-2 Market behaviour and Goldilocks recognition
        |
        v
WP-3 Broad scanner and coverage diagnostics
        |
        +--------------------+
        |                    |
        v                    v
WP-4 News/events       WP-5 Strategy registry, discovery
        |                    and suitability lifecycle
        +----------+---------+
                   |
                   v
        WP-6 Trading intelligence
        and opportunity selection
                   |
                   v
        WP-7 Trade management
        and independent risk
                   |
                   v
        WP-8 Learning and controlled
        paper/shadow operation
                   |
                   v
        WP-9 Execution-readiness assessment
                   |
                   v
        WP-10 Formal AMI philosophy (deferred)
```

WP-4 and WP-5 can have separate design work once WP-1 foundations are defined, but opportunity selection (WP-6) depends on both. WP-7 design can review existing risk foundations earlier, but integrated operational acceptance depends on the opportunity contract and trustworthy account/instrument data. WP-8 design can preserve the Stage 2A ledger early, but full outcome learning depends on the forecast, trade and risk records being defined.

## 6. What must not be done out of sequence

- Do not build a strategy selector before market-state recognition and strategy operating conditions exist.
- Do not call research candidate search a live opportunity scanner.
- Do not let news headlines or scanner alerts directly trigger orders.
- Do not rank opportunities with uncalibrated confidence percentages.
- Do not treat strategy templates, contest promotions, passing unit tests or backtest results as AMI approval.
- Do not integrate branches before a branch/file/test reconciliation and owner-approved integration decision.
- Do not replace Stage 2A evidence foundations with a new ledger.
- Do not duplicate sizing/risk code without first reconciling existing mechanisms.
- Do not copy the external Time Machine simulation method unchanged.
- Do not add providers, subscriptions, collection, M5 research or broker connections without explicit approval.
- Do not force a trade to satisfy the daily opportunity-search ambition.
- Do not draft the formal philosophy ahead of the core build.

## 7. Immediate next action

The original WP-0 branch-integration decision pack has been completed for the contest repository. The repository split now establishes `AMI` as the implementation target. The next appropriate task is a **read-only AMI baseline and selective-port design review**: inspect the new AMI scaffold, map each retained source foundation to the AMI capability architecture, identify dependencies and incompatibilities, and propose the smallest coherent first implementation package. It must not port code, run tests, change workflows, collect data or connect to a broker.

After that review, the owner can approve one bounded implementation task at a time. The dependency order remains WP-1 and WP-2 before scanner, news, strategy selection or trading-intelligence implementation.

## 8. Scope and non-claims

This plan is a proposed sequence, not a status declaration. It does not claim that any work package is implemented, tested, validated, approved or operational. It does not run tests, backtests, candidate searches, data collection or provider calls; change code/configuration/workflows; connect a broker; place/modify/cancel orders; or grant trading authority. All work remains subject to the canonical master plan, governance rules and explicit owner approval.
