# AMI Capability Reconciliation Map

**Status:** Initial documentation baseline — design/reconciliation only  
**Prepared:** 10 December 2026  
**Purpose:** Reconcile (1) existing AMI foundations in `bot-contest`, (2) required capabilities in the AMI master plan, and (3) selected capability ideas from the public `day-trader-skill` project. This map is a planning and traceability document, not evidence that a capability is implemented, validated or authorised.
**Repository-boundary update (10 December 2026):** The owner has established `joemoney888/AMI` as the dedicated AMI application repository. `bot-contest` is now the separate demo-account competition. All `bot-contest` findings in this map are historical source/reconciliation evidence only; they are not the target AMI codebase and are not assumed to be migrated. See the current [AMI master plan](AMI_MASTER_PLAN.md) and [repository structure decision](https://github.com/joemoney888/AMI/blob/ami-foundation/docs/REPOSITORY_STRUCTURE.md).


## 1. Authority, scope and source snapshots

### AMI authority

The controlling document is [AMI_MASTER_PLAN.md](AMI_MASTER_PLAN.md), read at branch `ami-master-plan-skills-integration`, commit `5cda71af997597b5408cc7669e5ae79d65038228`. It defines AMI as an automated trading management system. Research, market knowledge, scanners, news, strategy discovery, trading intelligence, trade management, risk, learning and validation are supporting capabilities of that system.

Related documents read at the same commit:
- [AMI_GOVERNANCE.md](AMI_GOVERNANCE.md)
- [AMI_ARCHITECTURE.md](AMI_ARCHITECTURE.md)
- [AMI_SKILLS_CATALOGUE.md](AMI_SKILLS_CATALOGUE.md)
- [AMI_RESEARCH_REGISTER.md](AMI_RESEARCH_REGISTER.md)

### Repository roles

- `joemoney888/ami-analysis-skills`: AMI plan, architecture, governance, specifications, research/analysis and AI development skills.
- `joemoney888/bot-contest`: trading-system implementation, strategies, research/evidence code and tests.
- `Jakeschincariol/day-trader-skill`: external reference project; not an AMI repository and not an authority over AMI design.

### Evidence snapshots used

The read-only `bot-contest` reviews RV-01 to RV-05 were previously performed against these recorded branch heads:
- `main`: `311c8ae385d95f8929958d2199871a9e1cc629b9`
- `ami-stage2-evidence-foundation`: `29c664665b48693be6bd613a8757ec218368ad00`
- `safety/freshness-and-stop-gates`: `85542e8babced8328a2773b489f80c6d2c71407f`

Other branch heads were also reviewed in the earlier audits; branch divergence means a feature found on one branch must not be assumed to exist on another or on `main`. These are audit snapshots, not a claim that the branches remain at those heads today. Recheck live heads and files before implementation.

External reference snapshot:
- Repository: [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill)
- Default branch: `main`
- Tree commit read: `3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd`
- Licence: MIT; copyright notice identifies Jake Schincariol (2026).
- The README describes eleven specialist skills. This reconciliation read the README and selected skill instructions; it was not a full independent code, security, data-provider or performance audit of that project.

## 2. Status meanings

- **Existing foundation:** relevant code or records were identified in a prior read-only audit. This does not imply complete integration or operational readiness.
- **Partial / fragmented:** some components exist, but the end-to-end AMI capability is incomplete or spread across branches/workflows.
- **Gap:** the capability was not identified as an integrated capability in the reviewed snapshot.
- **Reference idea:** a useful concept from the external project to assess and design for AMI; not adopted code and not evidence of AMI implementation.
- **Not authorised:** design may be documented, but implementation, experiments, collection, configuration or execution remain subject to the master plan and owner approvals.

## 3. Capability reconciliation

| AMI capability | Existing AMI / bot-contest position from RV-01–RV-05 | Useful day-trader-skill reference | Reconciliation / required direction |
|---|---|---|---|
| Market data, instruments, sessions and data quality | **Partial.** cTrader bars/quotes and instrument metadata; Alpha Vantage daily context; separate Tradytics GEX snapshots; symbol and history inventories. Known issues include bid-only historical bars, snapshot-based spread assumptions, incomplete calendar authority, no M5 history in the reviewed inventory, and symbol-count discrepancies. | Scanner's explicit universe handling, quote timestamps and refusal when data is stale/unavailable. | Preserve existing data/evidence foundations. Build a single AMI instrument/source/session registry with venue/product-specific mechanics, causal timestamps, measured-vs-modelled costs and explicit coverage/freshness reporting. No new provider or collection without approval. |
| Market understanding / Goldilocks | **Partial primitives, no integrated validated capability.** Causal EMA/ATR/RSI/efficiency features, confirmed swing pivots, broken levels and profile/value-area calculations exist in reviewed branches. No shared market-first recognition-to-selection operating loop was found. | Scanner setup descriptions and completed-bar discipline offer useful design prompts. | Market recognition must precede strategy selection. Record current state, evidence, uncertainty, developing/confirmed status and invalidation. Match strategies to intended conditions; distinguish market-recognition error, selection error and strategy failure. Never use hindsight to define conditions. |
| Market scanner and opportunity coverage | **Gap as an AMI operating capability.** Research searches strategy candidates over stored data; this is not a live/ongoing AMI opportunity scanner. | `trader-scanner`: broad universe scanning, setup detection, reasons for inclusion/exclusion, timeframe and data checks. | Design an AMI scanner across the approved initial universe (NAS100, US500, US30, XAUUSD, GBPUSD, EURUSD, WTI) and relevant timeframes. Rank candidates only under a predeclared, calibrated method. Report coverage gaps and why each market/setup was included or excluded. A scan result is not a trade instruction. |
| News and event intelligence | **Gap.** No integrated financial-news ingestion/interpretation or approved economic calendar was identified. | `trader-news` and `trader-analyst`: source attribution, publication/event times, filings, earnings context and event proximity. | Adopt the information model: source, publication time, event time, affected instruments, relevance, confidence, confirmed/estimated/speculative distinction and decision-time availability. Approved sources and collection require separate owner approval. Do not copy the external provider choices or assume their reliability. |
| Strategy discovery and lifecycle | **Partial research foundation, not operational AMI lifecycle.** Strategy templates include Donchian, EMA crossover, RSI reversal, momentum, time-of-day and ORB; train/validation/holdout and forward tracking exist in parts of the repo. Repeated holdout use and incomplete trial registration were identified. | Scanner setup taxonomy; entry/exit rule decomposition; explicit setup expiry and invalidation. | Preserve candidate search, evidence ledger and forward tracking. Add a versioned registry with hypotheses, intended/unsuitable/unknown conditions, dependencies, cost assumptions, lifecycle states and coverage-gap links. Selection/promotion must not reuse holdouts or happen automatically. |
| Opportunity ranking and forecast | **Gap as an integrated AMI decision layer.** Existing research candidate ranking is not cross-market, point-in-time trading intelligence. | Structured handoffs between scanner, news, entry, exit and risk skills. | Create one immutable, timestamped premarket opportunity record and timestamped intraday reassessments. Use the owner's approved A, B–Z, AA–ZZ ranking convention and calibrated confidence only when its scoring method has been agreed. Include direction, entry zones, targets, stop, R:R, horizon, expiry, invalidation, support/resistance evidence, relevant indicators and costs. Preserve the forecast rather than overwrite it. |
| Entry timing and activation | **Partial primitives, no shared AMI lifecycle.** Closed-bar and indicator code exists in reviewed branches; no integrated opportunity activation/expiry manager was identified. | `trader-entry`: waiting / triggered / expired states and bar-close confirmation. | Use explicit state transitions and completed-bar rules. Distinguish setup formation, activation, missed entry, expiry and invalidation. Use only data knowable at the time. No external entry code is presumed suitable for AMI's instruments or venue. |
| Exit planning and trade management | **Partial / fragmented.** Stops attached to entries, optional targets, time exits and event logging exist. A complete integrated AMI manager, including break-even/trailing and full lifecycle monitoring, was not found. | `trader-exit`: preplanned stop, target, time horizon and flat-by condition; `trader-alerts`: stop/target/time alerts. | Design one instrument-aware position lifecycle: entry, initial stop, multiple targets where justified, break-even/trailing rules, partial exits, time exit, invalidation, monitoring and final reconciliation. Alerting must distinguish notification from confirmed broker fill. |
| Position sizing and risk gate | **Existing foundation with material gaps.** Fixed risk-unit sizing, volume-step rounding, minimum/maximum lot checks, attached stops, per-bot daily realised-loss stop, account kill threshold and account/instrument checks were identified. Unrealised loss handling, total open risk, correlated exposure and complete integrated management remain gaps. | `trader-budget` and `trader-risk`: separate sizing calculation and independent PASS/BLOCK gate with explicit reasons. | Preserve and extend existing controls; do not create a duplicate risk system. Design independent pre-trade and ongoing portfolio/account checks, including open/unrealised risk, correlated exposure, aggregate exposure, data/account state and fail-closed behaviour. A PASS is not owner authorisation or execution permission. |
| Execution boundary | **Contest-specific automation exists.** Demo contest workflow can technically promote strategies after structural/synthetic checks; this does not establish genuine edge or AMI approval. User context confirms contest accounts are demo accounts. | `trader-broker`: explicit ticket review, per-order confirmation and paper default. | Keep demo-contest operation distinct from AMI authority. Do not import broker connectors or order code as part of this reconciliation. AMI requires separate research approval, risk approval, owner authorisation and execution permission. No broker access or order action is authorised here. |
| Learning, diagnostics and forecast review | **Partial.** Append-only hash-chained decision/trade ledger, point-in-time snapshots and causal features exist on Stage 2A branch. Research/doctor processes do not register every diagnostic trial in the ledger; forecast-vs-actual path diagnostics are incomplete. | `trader-timemachine` history/replay reports and `trader-alerts` event logs suggest useful output structures, not a validated method. | Preserve the append-only ledger and point-in-time snapshots. Add end-of-session scoring of forecast accuracy separately from hypothetical trade outcome and actual execution after costs. Record activation, target/stop sequence, MFE/MAE, timing, missed/untriggered opportunities and reasons. Retain failed candidates and negative outcomes. |
| Validation and testing | **Partial.** Existing unit/evidence foundations and train/validation/holdout structures exist, but trial registration, untouched holdout protection and inferential calibration remain unresolved. | External project includes offline fixtures and unit tests; its Time Machine uses a recent-history resampling design. | Adopt offline deterministic fixtures and reproducibility as testing ideas. Do **not** adopt the Time Machine method as an AMI validation method: its same-time-of-day sampling from a short recent window and intrabar stop/target ordering assumptions are not a substitute for causal, cost-aware, adequately powered validation. OD-09 thresholds remain open; VALIDATED is not reachable until separately agreed. |

## 4. Selected external ideas — disposition

The external project is a source of ideas, not a package to import wholesale.

### Retain as design requirements to reconcile with AMI

1. **Scanner:** broad coverage, transparent inclusion/exclusion, setup identification and explicit data-quality refusal.
2. **News/event intelligence:** source-aware headlines and filings, publication/event-time separation, event proximity and affected-instrument mapping.
3. **Completed-bar entry state:** waiting, triggered, expired and invalidated states; no use of unfinished bars.
4. **Exit planning:** stop, target, time horizon, flat-by rule and pre-entry invalidation.
5. **Independent risk gate:** a distinct PASS/BLOCK decision with reasons, separate from sizing and any execution authority.
6. **Budget/sizing calculation:** position size derived from a defined risk budget, stop distance and instrument constraints; integrate with AMI's portfolio risk rather than duplicate it.
7. **Alerts:** event-driven notification for price levels, stop/target conditions and time boundaries; alerts are not proof of fills.
8. **Structured handoffs:** explicit machine-readable records between scanning, context, opportunity, trade plan, risk and learning components.
9. **Refusal and offline testing:** deterministic fixtures, reproducible tests, explicit missing/stale-data refusals and clear safety boundaries.

### Rebuild or redesign; do not copy the method unchanged

- **Time Machine / Monte Carlo replay:** do not reproduce the current method unchanged. Its own documentation describes sampling historical five-minute bar ratios from a narrow recent same-time window to simulate the rest of a session. This can create unrealistic path dependencies and does not establish future odds. Any AMI scenario engine needs a separately specified causal model, realistic execution/cost treatment, uncertainty analysis and independent validation before use.
- **Scenario analysis:** preserve the user-approved goal of understanding possible trade paths and risk, but rebuild the method under AMI evidence governance. Simulated scenarios must never be presented as predictions or validated probabilities without evidence.

### Do not prioritise for current AMI scope

- **Pelosi tracker:** not a priority for the initial approved AMI universe and current capability sequence.
- **Standalone earnings analyst:** useful news/fundamental context where relevant, but not a separate priority ahead of broad market/news intelligence and the approved instrument scope.
- **External broker/order executor:** not to be imported or connected. It is outside this documentation task and AMI execution remains separately unauthorised.

### Attribution and licensing

The external repository declares the MIT licence. If AMI later reuses any substantial source code or other covered material, preserve the required copyright and licence notice and record the provenance in the appropriate third-party notices. The preferred approach is to implement AMI's own designs against AMI's architecture and existing codebase, using external material as a clearly attributed reference. Do not conceal copying or imply independently authored code where it is not.

## 5. Existing AMI work that must be preserved and integrated

The reconciliation must not treat AMI as a blank slate. The following foundations were identified in RV-01–RV-05 and should be located and verified again on the target branch before any implementation:

- Stage 2A append-only, hash-chained decision/trade ledger and point-in-time feature snapshots.
- Causal EMA, ATR, RSI, efficiency and volatility/trend feature calculations.
- Strategy templates and research split/holdout/forward-tracking foundations.
- Swing pivot, broken-level and volume-profile/value-area primitives.
- Existing sizing, lot rounding, stop attachment, daily/account loss limits, account/instrument checks and event logging.
- Existing cTrader instrument/bar/quote inventory, Alpha Vantage daily context and separately logged Tradytics GEX snapshots.
- Existing demo contest workflow and promotion mechanism, while keeping its technical gate separate from AMI's evidence/approval gate.

These items are branch-specific findings. Their presence in a reviewed branch is not proof they are integrated into `main` or form a complete AMI capability.

## 6. Required reconciliation workflow

Before designing implementation tickets:

1. Recheck the live branch heads and exact files in `bot-contest`; identify which branch contains each foundation and whether it is integrated.
2. Build a file/function-level trace for each row above: repository, branch, commit, file, function/interface, test/evidence and limitations.
3. Inspect the selected external skill implementation only where needed to understand a specific design idea. Keep the external project as a reference; do not copy wholesale.
4. Mark each AMI capability as existing foundation, partial, missing, blocked or awaiting owner decision, with evidence links.
5. Identify duplicates and integration points before proposing new components. Extend existing foundations where sound.
6. Define acceptance criteria and failure behaviour for each capability, including explicit coverage reporting and no-trade diagnostics.
7. Sequence work according to the canonical AMI roadmap and dependencies. Market understanding and Goldilocks suitability must precede strategy selection.
8. Obtain task-specific owner approval before any code changes, new research, tests/backtests, provider calls, data collection/refresh, workflow/configuration changes, broker access or trading action.

## 7. Boundaries and non-claims

This document does **not**:
- implement or change any code, strategy, configuration, workflow or data source;
- run tests, backtests, candidate searches or new experiments;
- call market-data/news providers, refresh data or establish new connections;
- approve a strategy, risk limit, paper-trading behaviour, broker connection, order or live trading;
- validate the external project's claimed performance or the suitability of its methods for AMI;
- declare any AMI capability complete, validated or operational.

The contest bots operate on demo accounts according to the owner's stated context. That is distinct from real-money exposure. The separate AMI concern is that demo-contest promotion or a technical gate must not be mistaken for AMI strategy approval.

## 8. Next deliverable

The next documentation step, after this map is reviewed, is a **file/function-level traceability matrix** for the capability rows: exact implementation locations, branch-specific status, tests/evidence, known defects, dependencies and acceptance criteria. This is still a review/design deliverable. Any implementation or research step requires its own explicit approval.
