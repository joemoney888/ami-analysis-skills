# AMI source foundation assessment — 10 December 2026

**Status:** Read-only assessment complete; no implementation or migration authority  
**Canonical authority read:** `docs/AMI_MASTER_PLAN.md` at `ami-master-plan-skills-integration`, commit `786ca5e948f4edea1f5d4e335de7c55ba23dcfaf` (blob `bdb9b8db4be0b409ed5f53c62021df19acd83edc`).  
**AMI target snapshot:** `joemoney888/AMI`, branch `ami-foundation`, commit `79254f1fcdc7257ede5a740c1fbe493505d1b642`.  
**Source repository:** `joemoney888/bot-contest`; source branches and exact snapshots are listed below.

This document records a source-code and repository assessment. It does not assert that any source capability is integrated into AMI, does not authorise copying code, and does not approve tests, research, data collection, provider access, broker access or trading.

## 1. Executive conclusion

There is useful, reusable engineering work in the existing contest repository, particularly the Stage 2A evidence foundation. The correct approach is **selective adaptation into the dedicated AMI repository**, not merging historical contest branches and not copying the contest trading system.

The strongest first candidates are:

1. Point-in-time, append-only evidence records and integrity checks.
2. Causal feature computation and feature-at-decision snapshots.
3. Per-instrument freshness classification with explicit unknown/unavailable states.
4. Honest spread/cost provenance that refuses to invent historical execution costs.
5. Detailed simulation records and forward-only decision/outcome reconciliation.
6. The corrected reporting principle that screening or a promising candidate is not proof of an edge.

These are valuable foundations, not complete AMI capabilities. Each needs an AMI-native interface, additional requirements, independent tests and a clear evidence status before use.

The contest's search/strategy engine, data collector, bot runner, account sizing, order controls and contest workflows should **not** be migrated wholesale. They are coupled to a separate competition, its provider/account assumptions and its own lifecycle. AMI needs its own market-first architecture, instrument/venue model, strategy registry, scanner, independent risk layer and permission boundary.

## 2. Exact repository snapshots

| Purpose | Repository / branch | Commit read |
|---|---|---|
| Canonical AMI plan | `ami-analysis-skills / ami-master-plan-skills-integration` | `786ca5e948f4edea1f5d4e335de7c55ba23dcfaf` |
| AMI target scaffold | `AMI / ami-foundation` | `79254f1fcdc7257ede5a740c1fbe493505d1b642` |
| Contest current main | `bot-contest / main` | `7766b856adcd0e508fbb4e2dc909a14dd0bbde88` |
| Stage 2A evidence source | `bot-contest / ami-stage2-evidence-foundation` | `29c664665b48693be6bd613a8757ec218368ad00` |
| Freshness/STOP source | `bot-contest / safety/freshness-and-stop-gates` | `85542e8babced8328a2773b489f80c6d2c71407f` |
| Analysis-skills corrections | `bot-contest / ami-analysis-skills-corrections` | `bd11bd472184501c02ec481f260253896d1ce662` |

The AMI scaffold tree at the recorded commit contains only `README.md`, `LICENSE`, `.gitignore`, `pyproject.toml`, two foundation documents, `src/ami/__init__.py` and `tests/README.md`. It has no operational market-data, strategy, scanner, risk, trade-management, broker or execution implementation.

### Branch divergence is a migration hazard

GitHub's current compare results at the snapshots above:

| Compare | Ahead | Behind | Merge base |
|---|---:|---:|---|
| `main` → `ami-stage2-evidence-foundation` | 6 | 259 | `5c5b50d6d30304703bb08f695785865937ac06ee` |
| `main` → `safety/freshness-and-stop-gates` | 31 | 84 | `e7f51fae264243270a8a3ef06bbf829a8be3d3b3` |
| Stage 2A → safety | 206 | 6 | `5c5b50d6d30304703bb08f695785865937ac06ee` |

The branches are substantially diverged. A merge or broad cherry-pick is not a safe migration strategy. Use exact source files/commits as references and port only individually approved components after reconciling their dependencies.

## 3. Stage 2A evidence foundation — preserve the ideas, adapt the implementation

Source: `bot-contest@29c664665b48693be6bd613a8757ec218368ad00`.

| Source file | What it provides | Assessment |
|---|---|---|
| `research/ledger.py` | JSONL event ledger; sequence and previous/content SHA-256 chain; duplicate, future-time, backward-clock, invalid trade lifecycle and corrupt-chain checks; trial-count records. | **High-priority adaptation candidate.** Keep append-only event history, explicit schema/version and refusal-on-integrity-failure. Strengthen concurrency/locking, atomicity/recovery, schema evolution, event identity, audit export and independent integrity verification. A hash chain is tamper-evident, not tamper-proof; Git history is only a second control, not an immutable audit store. |
| `research/features.py` | EMA20/50, Wilder ATR14/RSI14, efficiency ratio, trailing-median volatility/trend states and direction state. | **High-priority adaptation candidate.** Retain causal computation and feature snapshots, but version definitions and ensure every feature declares input timeframe, bar-close/availability time, warm-up, missing-data behaviour and instrument semantics. |
| `research/freshness.py` | Per-instrument fresh/stale/unknown/unavailable status using completed bars and the Stage 1 calendar rules. | **High-priority adaptation candidate.** Preserve all four states and per-instrument reporting. Calendar logic is inferred, not broker-verified; AMI needs venue/instrument-scoped session calendars and DST/holiday handling. |
| `research/spreadinfo.py` | Distinguishes one historical reference snapshot from a genuinely timestamped spread at decision time; rejects future, stale or untimestamped quotes. | **High-priority adaptation candidate.** Preserve the strict provenance rule. Do not treat the one-time snapshot as historical spread. Extend the model for bid/ask, commission, financing, slippage, liquidity and instrument-specific execution mechanics, each with provenance. |
| `research/trade_records.py` | Idempotent decision/entry/exit reconstruction with signal-time features, freshness, cost assumptions, knowable-at and late flags; open-at-data-end trades are not outcomes. | **Adapt after AMI event schema is agreed.** Keep decision-time snapshots, forward-only recording and late/reconstruction labels. Separate forecast, simulated outcome, paper position and actual execution events; do not imply that a simulated entry is an authorised order. |
| `research/backtest.py` | Optional detailed trade path records while retaining the existing simulator return contract. | **Candidate, not yet validated for AMI.** Preserve detailed event/path output and regression equivalence as design goals. Review fill, gap, intrabar, spread, financing, commission and slippage assumptions before reuse. |
| `research/paper.py` | Forward-only paper reporting and ledger reconciliation. | **Selective adaptation.** Keep clear separation between forecast, simulated trade and forward observation. Do not carry over its current strategy-contender assumptions as AMI's runtime. |
| `research/doctor.py` | Screening health and a corrected `NO PROVEN EDGE` verdict rather than misleading trade-worthy wording. | **Preserve reporting rule.** A doctor/report must distinguish screening, candidate status, validated edge, operational suitability and strategy approval. The existing policy-weight adjustment is not an AMI strategy-selection authority. |
| `research/tests/test_stage2a.py` | Tests for chain integrity, duplicate/time guards, causal truncation, spread provenance, freshness, idempotency, late flags and doctor wording. | **Test ideas are useful.** Re-author AMI tests against AMI interfaces; do not assume the old suite is sufficient or passing on the target branch. |

### Known Stage 2A limitations

The Stage 2A evidence note `research/STAGE2A_EVIDENCE.md` records:

- Historical bars are bid-only.
- There is one bid/ask snapshot with one file-level timestamp and no per-quote timestamps; closed-market quotes may be old.
- There is no historical spread series and no measured spread at past decision times.
- The backtest uses a modelled constant snapshot-spread multiplier; slippage, commission and swap are not fully modelled.
- Freshness calendars are inferred rather than broker-verified.
- The ledger only records forward observations from the next run onward; it does not invent a historical ledger.
- A probable symbols-refresh issue in the existing research workflow was identified and left unfixed.

The Stage 2A note also flags a small look-ahead in the older `templates.atr` warm-up calculation, mitigated there by a large warm-up setting. Do not port that ATR implementation unchanged. The separate Stage 2A `features.py` ATR explicitly delays values until sufficient true ranges exist and has a truncation test.

The source note describes a particular Stage 2A test history. The current AMI assessment did **not** run any tests. Historical test statements in `AMI_RESEARCH_REGISTER.md` remain historical records, not a fresh verification of the current branches.

## 4. Freshness and STOP branch — retain per-instrument safety, redesign the global gate

Source: `bot-contest@85542e8babced8328a2773b489f80c6d2c71407f`.

The branch adds:

- `research/freshness_gate.py`: a gate that allows analysis only if the enabled universe is non-empty and every enabled instrument is explicitly fresh.
- `research/tests/test_freshness_gate.py`: tests for empty, stale, unknown, unavailable and malformed states, plus checks that downstream search/doctor/paper do not load the universe when the global gate blocks.
- `.github/workflows/safety-tests.yml`: a branch-scoped test workflow.

**AMI decision:** do not adopt the all-instruments-must-be-fresh rule unchanged. AMI is intended to scan multiple instruments. One stale or unavailable instrument should be explicitly reported and should normally block only decisions that depend on that instrument/data scope. It must not silently disappear, but it should not automatically block unrelated fresh instruments. Reserve a global stop for genuine global integrity, account, security or operational failures, under a separately specified policy.

The STOP workflow change is contest/research automation behaviour. It is not an AMI runtime component and must not be copied as a side effect. No workflow was changed in this assessment.

## 5. Existing main-branch components — reference material, not AMI modules

The current `bot-contest/main` snapshot contains useful but strongly coupled systems:

| Source area | Observed capability | AMI disposition |
|---|---|---|
| `research/collect.py`, `connector/*` | cTrader/FxPro-oriented symbol, bar and quote collection. The collector imports contest runner/config/safety modules. | Do not port as-is. Design a provider-neutral market-data interface, instrument/venue metadata model, source provenance and read-only adapters separately. Any provider call or new data collection needs its own approval. |
| `research/templates.py`, `swing.py`, `profile.py` | Existing strategy templates, swing structure, higher-timeframe mapping and volume-profile/value-area primitives. | Keep as candidate source concepts. Audit each calculation for causal timing, market-specific validity, timeframe alignment and test coverage. Strategy templates are hypotheses, not approved AMI strategies. |
| `research/search.py`, `backtest.py`, `gate.py` | Randomised template/parameter search, train/validation/holdout splits, cost cap, holdout veto and random-timing comparison. | Do not transplant as AMI's Strategy Discovery and Adaptation subsystem. It searches a bounded set of existing templates and does not implement the complete Goldilocks market-state → suitability → selection process, strategy registry/lifecycle or cross-strategy operating-condition contracts. Simulator and validation methods require a separate audit. |
| `research/doctor.py`, `paper.py`, `postmortem.py` | Candidate diagnostics, paper leaderboard and trade postmortems. | Useful reporting and outcome-attribution concepts. Reconcile with AMI's immutable original forecasts, intraday reassessments, missed/untriggered opportunities and distinct recognition/selection/strategy/execution error categories. |
| `runner/safety.py`, `sizing.py`, `strategy_gate.py`, `live_gate.py`, `orders.py` | Contest-specific demo account checks, lot/volume sizing, strategy-file restrictions and order interfaces. | Do not migrate into AMI as an account-protection design. Preserve the general ideas of independent risk gates, demo/live separation, constrained strategy interfaces and conservative sizing, but specify AMI's own account, portfolio, correlation, drawdown, exposure and kill-switch policies. The contest's risk controls belong to the separate contest system. |
| `bots/us_calendar.py` | US calendar helper. | Not a news or event-intelligence subsystem. AMI still needs source-attributed economic calendar/news ingestion, event relevance, timing, confidence and impact treatment, subject to approval. |
| `research/ideas/*`, `research/upcomers/*` | Strategy hypotheses and external/upcomer research records. | Treat as research ideas with provenance and status, not approved rules or validated edge. Assess each separately against the approved AMI universe and Goldilocks requirements. |
| `.github/workflows/*`, `config/*`, contest bot folders and logs | Automated contest execution, research schedules, contest configuration and historical contest activity. | Keep in `bot-contest`. Do not copy or modify as part of AMI foundation work. |

The current main tree has no dedicated broad-market scanner module and no integrated news/event intelligence module. The strategy search is not the same thing as a runtime scanner: it searches candidate rule configurations against stored history. A calendar helper alone is not the news capability defined by the master plan.

## 6. Instrument and evidence alignment

The AMI master plan's initial approved knowledge/scanning universe is NAS100, US500, US30, XAUUSD, GBPUSD, EURUSD and WTI. Existing contest datasets and metadata cover a much broader set of broker symbols and aliases, and the analysis-skills source has its own historical instrument list. Those universes are not interchangeable.

Before any AMI data implementation:

- Establish canonical AMI instrument IDs separately from broker/provider symbol names.
- Map each instrument to verified venue/product mechanics, timezone, session calendar, tick/lot/contract rules, costs and source availability.
- Preserve provider symbol aliases and source-specific metadata without treating them as universal instrument definitions.
- Report unsupported or unverified instruments as such; do not silently substitute a similar symbol.
- Keep knowledge/scanning approval separate from permission to connect to a venue or execute there.

Stage 2B M15/H1 work in the research register is explicitly exploratory and not validated; reported significance outputs were withdrawn after calibration concerns. It is not evidence of a directional or trading advantage. M5 remains closed. Do not use these findings to justify a timeframe or strategy promotion.

## 7. Recommended AMI-native adaptation sequence

This is a proposal only; it does not authorise implementation.

1. **Agree shared domain contracts:** canonical instrument identity, timeframe/bar timestamps, completed-bar semantics, source provenance, event IDs, decision/knowable timestamps, evidence status and versioned schemas.
2. **Evidence ledger:** port/adapt the append-only event-ledger concept with robust integrity, concurrency, recovery, migration and audit requirements.
3. **Causal market features:** adapt the Stage 2A feature calculations and tests into a versioned AMI feature interface. Keep feature computation separate from strategy logic.
4. **Per-instrument data quality/freshness:** adapt four-state classification with AMI venue-scoped calendars; preserve instrument-level reporting and scoped blocking.
5. **Cost and execution provenance:** retain strict unknown-vs-measured distinction; specify bid/ask, spread age, slippage, commission, financing and instrument mechanics.
6. **Decision and outcome records:** separate immutable premarket forecast, reassessments, hypothetical simulation, paper position and any future authorised execution record.
7. **Only then** evaluate scanner, Goldilocks market-state recognition, strategy registry/suitability, opportunity ranking, independent risk and trade-management modules against their own specifications.

The first coherent implementation package should be a bounded, offline-only AMI evidence/data-foundation slice. It should not include provider connectivity, strategy search, backtests, scanner operation, paper trading, broker integration or order-capable code.

## 8. Permissions and work not performed

- Source repositories were inspected read-only.
- No source file, branch, workflow, configuration, contest bot, data file or log was changed.
- No source code was copied into `AMI`.
- No tests or workflows were run by this assessment.
- No backtests, strategy searches, experiments or new research were run.
- No provider calls, data collection/refresh, broker calls, account actions or trading actions occurred.
- No AMI implementation, strategy, risk policy, paper operation or execution permission was approved.

**Next owner decision:** whether to authorise a separate, bounded design/implementation task for the AMI-native offline evidence/data-foundation slice described in section 7. The exact files, interfaces, tests and acceptance criteria should be agreed before code is written.
