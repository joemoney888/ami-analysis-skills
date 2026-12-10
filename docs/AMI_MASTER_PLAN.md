# AMI master plan — single source of truth

**AMI = Artificial Money Intelligence.**

AMI is intended to become an intelligent, automated **trading management system**. Research, analysis and testing are supporting capabilities: they exist to help AMI understand markets, discover and evaluate strategies, make trading decisions, manage positions and protect its trading account. They are not the end product.

This document is the single source of truth for AMI's purpose, capabilities, roadmap, status and approval boundaries. Every LLM, developer and reviewer working on AMI must read it before starting work and use it when reporting, designing, coding or testing.

**Status labels:** COMPLETE, IN PROGRESS, EXPLORATORY, AWAITING APPROVAL, NOT STARTED, BLOCKED. A written design is never COMPLETE. A test passing does not by itself establish trading value or authorise deployment.

## 1. The AMI vision

AMI's purpose is to find, evaluate and manage trading opportunities across the markets, every trading day, while protecting the capital that allows it to continue operating.

AMI must not become trapped by a small collection of fixed strategies. It must be able to recognise when its current trading rules do not fit market conditions, discover alternative strategies, evaluate them properly and select suitable approaches when they have earned approval.

The intended daily operating ambition is active market participation: AMI should scan its available markets and search for suitable opportunities every trading day. If its current strategies cannot identify an opportunity, that is a capability gap to investigate—not a reason to stop looking. AMI must broaden its analysis and strategy coverage. It must not manufacture a trade or bypass a genuine data, risk, account or operational safety block merely to meet a daily target. Any day without a trade should have a clear, recorded explanation and be treated as an outcome to review, not an automatic success.

AMI is not expected to predict every market move. It is expected to keep searching, evaluating, adapting and managing risk intelligently.

## 2. Core capabilities AMI must have

1. **Market data and operational foundations** — reliable instrument information, market data, timestamps, trading sessions, costs, data-quality checks and operational monitoring.
2. **Market intelligence and condition recognition** — understand the market before selecting a strategy: identify price behaviour, trends, ranges, volatility, support/resistance, breakouts, false breakouts, retests, reversals, structural transitions and the conditions currently present. This is the first decision layer on which strategy suitability and opportunity selection depend.
3. **Market scanners** — continuously scan the available instruments and timeframes for developing activity and potential opportunities; explain why instruments are included or excluded.
4. **News and event intelligence** — monitor relevant financial news, economic calendars and scheduled events; assess relevance, source reliability, timing and potential market impact.
5. **Strategy discovery and adaptation** — identify when existing rules do not fit; discover new strategies and combinations of rules; evaluate, compare, select, monitor, improve, replace or retire strategies.
6. **Trading intelligence and opportunity selection** — evaluate and rank opportunities across instruments and strategies, compare reward and risk, identify conflicts and decide what action is appropriate.
7. **Trade management** — manage the complete trade lifecycle: entry, position sizing, stops, targets, monitoring, adjustments, invalidation and exit.
8. **Risk and account protection** — manage per-trade, instrument, correlated and total exposure; account limits; operational failures; and conditions that require blocking or stopping activity.
9. **Learning and performance improvement** — record decisions and outcomes, evaluate strategy and execution performance, investigate losses and missed opportunities, and improve using reliable evidence.
10. **Controlled validation and execution readiness** — verify components in isolated tests and paper environments before any separately authorised live capability.

These are connected capabilities of one trading system, not separate end products. Research and evidence controls support the capabilities above.

## 3. Intended development roadmap

The order below is the target product roadmap. It is not a claim that the work is complete, nor permission to start a gated activity. Dependencies and owner approvals still apply.

| Phase | Capability / outcome | Current status |
|---|---|---|
| 0 | Establish reliable foundations: repository/evidence integrity, data quality, provenance, operational controls | IN PROGRESS; see Stage 2A and repository reconciliation notes below |
| 1 | Market data and instrument foundations | PARTLY BUILT / IN PROGRESS; verify each source and instrument before use |
| 2 | Market understanding: price behaviour, market structure, volatility and changing conditions | NOT STARTED as a validated capability; no unapproved regime research |
| 3 | Market scanners and opportunity detection across instruments/timeframes | NOT STARTED |
| 4 | News and economic-event intelligence | NOT STARTED; approved data sources are not yet established |
| 5 | Strategy discovery, suitability and adaptation | NOT STARTED as an operational capability; strategy selection must not rely on hindsight |
| 6 | Trading intelligence: compare opportunities and make explainable decisions | NOT STARTED |
| 7 | Trade management and independent risk/account protection | NOT STARTED as an integrated operational system; paper-only design work must be labelled accurately |
| 8 | Learning, performance monitoring and controlled paper trading | NOT STARTED as a complete operating capability |
| 9 | Execution-readiness assessment | NOT STARTED and BLOCKED until prior capabilities, cost evidence, safeguards and formal review are sufficient |
| 10 | AMI philosophy | DEFERRED until the other core system capabilities have been built; then develop and add it as a guiding layer |

Research, testing, evidence integrity and independent review are supporting workstreams throughout the roadmap. They must serve the development of AMI as a trading management system and must not displace that purpose.

## 4. Strategy discovery and daily opportunity search

Strategy discovery and adaptation is a core AMI capability, not an optional future extra.

AMI should be able to:
- understand and describe current market conditions first, using only information available at the decision time; market understanding is a prerequisite for strategy selection, not an optional filter applied after a strategy has been chosen;
- maintain an explicit account of the conditions, behaviours, dependencies and failure environments for each strategy candidate, distinguishing intended operating conditions from conditions in which it is unsuitable or untested;
- match the current market to the most suitable available strategy or strategy combination, comparing alternatives rather than defaulting to one familiar rule set;
- recognise when conditions are changing and reassess whether the selected strategy remains suitable before, during and after a trade;
- identify where current strategies are unsuitable, unavailable or deteriorating, without treating poor performance outside a strategy's intended conditions as sufficient evidence that the strategy itself is invalid;
- search for alternative trading approaches and rule combinations;
- document each candidate's hypothesis, entry/exit rules, instruments, timeframe, costs, risks and intended market conditions;
- evaluate candidates without leaking holdout information or repeatedly selecting on the same evidence;
- compare candidates against sensible baselines and existing strategies;
- promote, monitor, pause, improve, replace or retire strategies through controlled approval gates;
- keep scanning and searching when one strategy family does not fit.

A new idea is not automatically a deployable strategy. It must earn confidence through appropriate evidence and pass risk and operational controls before it can receive trading authority. Discovery, evaluation, approval and execution remain separate steps.

**Market-first / Goldilocks operating principle:** AMI must understand the market conditions that exist at the time before choosing which strategy to apply. Strategy performance and suitability are conditional on those conditions. A strategy must not be declared invalid, ineffective or without an edge merely because it was tested or attempted when its intended operating conditions were absent. AMI must assess whether the strategy was suitable for the conditions, whether those conditions were correctly recognised, and whether the strategy behaved as expected when they were present. Equally, a market-condition explanation must not excuse poor results when the strategy was used within its claimed conditions. AMI must learn both sides: how to recognise the market and how to select the right strategy for it. This principle does not permit retrospective condition selection, unapproved research, or relaxed evidence, risk or approval controls.

## 5. News and market scanners

Scanners and news intelligence are explicit roadmap capabilities:
- Scanners cover the approved instrument universe and relevant timeframes, not just one favoured symbol or pattern.
- Scanner outputs are opportunities to investigate, not automatic trade instructions.
- News/event intelligence records source, publication/event time, relevance, confidence and whether information was knowable at the decision time.
- Confirmed facts, estimates and speculation must remain distinguishable.
- No new data provider, subscription, collection or refresh is permitted without owner approval.

## 6. Current repository position and existing work

AMI is coordinated across three repositories with separate responsibilities:

- **`joemoney888/ami-analysis-skills`** — canonical master plan, architecture, governance, specifications, market-knowledge catalogue, research/evidence protocols and AI development skills. The current documentation branch is `ami-master-plan-skills-integration`. This repository is the authority for project direction; it is not the application implementation repository.
- **`joemoney888/AMI`** — the dedicated AMI application implementation repository. Application code, application tests, runtime interfaces and implementation-specific documentation belong here. The initial `ami-foundation` branch is a structural scaffold only; it contains no operational trading capability.
- **`joemoney888/bot-contest`** — the independent LLM trading-bot competition and its demo-account bots, workflows and contest results. It is not the AMI application repository. Preserve its contest operation; do not alter its code, configuration or workflows as collateral AMI work.

The new AMI repository was created from its initial `main` commit `707c027ff4b270081bc1cfc0bc7472829d1fd2b4`. Its initial scaffold was created on branch `ami-foundation`, ending at `79254f1fcdc7257ede5a740c1fbe493505d1b642` at the time this plan was updated. The scaffold contains project documentation, minimal Python packaging metadata and an empty application namespace/test placeholder only. It is not a completed application, and no existing trading code has been migrated.

Existing code and evidence in `bot-contest` remain potential source material for read-only assessment and selective adaptation. In particular, Stage 2A evidence-foundation work was identified on the separate branch `ami-stage2-evidence-foundation`; it is not assumed to be present in `bot-contest/main` or in `AMI`. Any future port must identify exact source branch/commit/files, dependencies, tests, licence/provenance and known limitations before implementation. Preserve append-only evidence history; do not wholesale-merge historical branches or copy the contest system wholesale.

The earlier repository snapshots and branch comparisons recorded in `AMI_CAPABILITY_RECONCILIATION_MAP.md`, `AMI_FILE_FUNCTION_TRACEABILITY_MATRIX.md` and `WP0_BRANCH_INTEGRATION_DECISION_PACK.md` are dated evidence, not live verification. Re-fetch current repository, branch, commit and files before relying on them.

Do not change `bot-contest` or the default branch/protections of any repository unless the owner explicitly authorises that exact repository and action. The creation of the `AMI` repository and its foundation branch does not authorise trading implementation, research, data collection, broker access or execution.

## 6A. Repository responsibilities and AI development skills

The three repositories are coordinated parts of one AMI project, not competing projects:

- `ami-analysis-skills` owns the plan, specifications, governance, research knowledge and AI contributor skills.
- `AMI` owns the actual AMI application implementation and its tests.
- `bot-contest` remains an independent demo-account competition. It may provide source material for a separately authorised read-only review and selective adaptation, but it is not the target AMI codebase.

The specialist trading-rule code-development skill is maintained in `ami-analysis-skills` and, when explicitly authorised, guides implementation in `AMI`. It must read the canonical master plan first, inspect the live `AMI` branch and interfaces, work only on an approved feature branch and report exact files, commits, tests and limitations. Any reference to `bot-contest` must be clearly labelled as a source review or a separately authorised change to the contest repository; it must never be treated as the default AMI implementation target.

The skill itself grants no repository write permission, research permission, strategy approval, promotion, merge or execution authority. Each action remains subject to its own explicit owner approval. Do not duplicate or replace existing foundations merely because they currently live in the contest repository; assess and selectively adapt them into AMI with traceable provenance.

## 7. Evidence, testing and research rules

- Distinguish design, implementation, unit tests, integration tests, simulation, historical reconstruction, backtest, paper-shadow and prospective observation.
- Report only tests actually run, with command/workflow, commit, result and limitations where available.
- Never invent results, imply an unrun test passed, or describe exploratory findings as validated.
- Preserve holdouts and prevent leakage, hindsight selection and unrecorded repeated testing.
- Record data source, timestamps, costs, assumptions, exclusions and provenance.
- A strategy's historical performance does not guarantee future performance.
- A strategy or scanner alert is not automatically a trade recommendation.
- No candidate receives trading authority merely because a backtest or review is positive.
- A written design or passing unit tests do not make a capability production-ready.

The detailed evidence requirements and historical findings are maintained in `AMI_RESEARCH_REGISTER.md`. The module-level specifications and status are maintained in `AMI_SKILLS_CATALOGUE.md`.

## 8. Owner approval and safety boundaries

The following require explicit written owner approval before action:
- any new data collection, refresh, provider, subscription or paid service;
- any new experiment, study, backtest campaign or candidate search not already authorised;
- M5 research (currently closed) or any other gated timeframe/research programme;
- changes to trading strategies, paper-trading behaviour, trading configuration, collection schedules or workflows;
- broker access, credentials or connection;
- any action that could place, modify or cancel an order;
- enabling autonomous or live trading;
- merging branches or changing protected/default branches.

Approval for one step is not approval for the next. Documentation work on this branch does not authorise code changes, experiments, collection or trading. Do not change `main`, repository protections or `path-guard.yml` without explicit approval.

Risk controls must fail safely. Missing, stale, contradictory or unverified critical data must be visible and must not silently become a valid input. A safety block is not an excuse for poor strategy coverage; it is a distinct operational condition that must be reported and investigated.

## 9. Rules for every LLM and contributor working on AMI

Before any work:
1. Read this master plan first.
2. Read `AMI_GOVERNANCE.md` and the relevant parts of `AMI_ARCHITECTURE.md` and `AMI_SKILLS_CATALOGUE.md`.
3. Read `AMI_RESEARCH_REGISTER.md` before discussing or changing research/evidence.
4. Check the live repository, branch, commit and relevant files. Do not rely on stale handovers.
5. Confirm the exact task and its approval status. If approval is missing, stop at review/design and ask.
6. Do not assume another LLM's claims are correct; independently verify material claims where possible.

Every report, handover, coding task and test report must state:
- which AMI capability and roadmap phase it serves;
- repository, branch and starting/ending commit;
- exact files changed (or confirm read-only);
- work performed and work deliberately not performed;
- tests/commands actually run and their results;
- evidence class, data provenance and limitations where relevant;
- outstanding defects, dependencies, risks and owner decisions;
- whether the result is design-only, implemented, tested, validated, approved or operational.

Never:
- claim work is complete because a document or design exists;
- invent test results or repository facts;
- overwrite or silently alter existing evidence;
- start unapproved research or data collection;
- change broker settings or trading configuration;
- enable broker access, order placement, live trading or autonomous execution;
- treat lack of a signal from one strategy as proof that no market opportunity exists;
- force a trade, bypass risk controls or conceal a no-trade day.

If a daily opportunity search produces no eligible trade, report what markets and strategies were searched, what was found, the specific reason no trade qualified, whether the cause was a safety block or a strategy/coverage gap, and what investigation is proposed. Do not describe an unexplained failure to find opportunities as normal success.

If unsure, stop and ask the owner.

## 10. Philosophy — deliberately deferred

AMI's formal philosophy is a planned final addition, after the other core capabilities have been built. It will define the system's guiding beliefs and principles about markets, opportunity, risk, capital, adaptation, learning and decision-making.

Do not allow philosophy drafting to delay the core build. Do not invent or prematurely declare the final philosophy. Preserve relevant owner-approved principles for that later phase.

## 11. Open owner decisions

Existing unresolved repository, research and evidence decisions remain listed in the final section of `AMI_RESEARCH_REGISTER.md` and the relevant changelog entries. New decisions must be recorded clearly with the question, options, consequences and approval status. Never convert a recommendation into an owner decision without explicit confirmation.

## 12. AMI offline evidence foundation — Stage A correction record

**Owner authorisation:** The owner approved the consolidated Offline Evidence Foundation Correction Specification v0.1 on 10 December 2026. This authorises the bounded Stage A corrections only; it does not authorise a merge, provider/data ingestion, research, broker access, trading or changes to `bot-contest`.

**Implementation repository:** `joemoney888/AMI`  
**Implementation branch:** `feature/offline-evidence-foundation`  
**Starting reviewed commit:** `902fb6d519481f2f24d959be8dc2d058cb892461`  
**Stage A implementation commit:** `7323bf75c6654dcbf3b839a24b02390099f0ce97`  
**CI:** GitHub Actions run [48657476038](https://github.com/joemoney888/AMI/actions/runs/48657476038) — Python 3.11 offline unit tests, **21 tests passed**.

### Stage A scope completed

- **C01 — recording time:** ledger append timestamps are generated from the ledger's UTC clock; callers cannot supply an append timestamp. A clock can be injected at ledger construction for deterministic tests.
- **C02 — late-arriving events:** global event-time ordering is no longer enforced across the ledger. Append/recording chronology remains monotonic.
- **C03 — completed-bar flag:** `Bar.complete` requires an actual boolean.
- **C09 — ledger verification:** verification revalidates record shape, field types, schema version, event ID/kind, payload root, timestamps, timing constraints and hash-chain links. Boolean schema versions are rejected.
- **C10 — incomplete final record:** a non-empty JSONL file without a final newline is rejected by verification and append. Automated recovery is not implemented; explicit quarantine/recovery is required.
- **C15 — bar knowability:** `Bar.available_at` records when a completed bar became available to AMI, separately from `end_at` and provider `retrieved_at`. Historical feature cutoffs include only bars with explicit availability no later than the cutoff; unknown availability is excluded.

### Status and boundaries

Stage A is **implemented and CI-tested**, but has not yet received a fresh independent review. It is not a production or trading capability. The implementation remains on its feature branch; no merge to `main` is authorised. Stage B and Stage C from the approved correction specification remain pending and require their own bounded implementation/review reporting. The implementation did not access market data, providers or brokers, run research/backtests, enable trading, or modify `bot-contest`.

The exact specification, implementation commit, CI result and outstanding review status must be retained in future handovers. Passing tests do not establish trading value, production readiness or execution authority.

