# WP-0 Read-Only Branch Integration and Evidence-Preservation Decision Pack

**Status:** Review completed — recommendations only; no integration or implementation authorised  
**Review date:** 10 December 2026  
**Canonical AMI authority:** `docs/AMI_MASTER_PLAN.md`, `ami-master-plan-skills-integration`, commit `00debee971f71eac1fbd7f72f599e5794a2b2e71`  
**Scope:** Read-only comparison of current `bot-contest` main, Stage 2A evidence foundation and safety/freshness branch, with a refreshed inventory of related branches.
**Superseding repository decision (10 December 2026):** Following this review, the owner created `joemoney888/AMI` as the dedicated AMI application repository. The earlier recommendation to create an integration branch from `bot-contest/main` is superseded as the AMI implementation route. `bot-contest` remains the independent demo contest. Any future Stage 2A/safety adaptation must target `AMI`, begin with a fresh source review and receive separate task-specific implementation/test approval. This decision pack remains a historical read-only record of the source-branch comparison; it does not authorise a port or change to contest workflows.


## 1. Executive decision

**Do not merge either development branch wholesale into `main`. Do not discard either branch.**

The recommended route is a controlled, selective integration on a new working branch created from the then-current `bot-contest/main` head, after the owner authorises implementation and test activity.

- Treat Stage 2A as the primary source for the append-only evidence foundation and its supporting causal features, freshness classification, spread provenance and paper-trade reconciliation.
- Treat the safety branch as a source of additional fail-closed safeguards and workflow-stop ideas, not as the integration base.
- Reconcile the different freshness semantics before adopting the safety gate. Stage 2A records freshness per instrument and skips non-fresh instrument/strategy pairs. The safety gate blocks the entire research universe if any instrument is not explicitly fresh. That is a material behaviour difference.
- Preserve current `main` data and generated research outputs. Do not replace them with older branch snapshots.
- Keep Stage 2B preregistration documents and research status separate from the code integration decision. They do not authorise a study or validate a statistical method.
- No code, tests, workflows, configuration, provider calls, data collection, broker actions or trading behaviour were changed or initiated by this review.

This is a recommendation, not an owner decision. The next step requires explicit approval for a bounded implementation/integration task.

## 2. Authority and exact repository snapshots

The canonical master plan was re-fetched and read first at the exact AMI planning branch head recorded above. Governance, architecture, skills catalogue and research register were also read at that same planning commit.

### 2.1 `bot-contest` branch heads

| Branch | Exact head at review | Purpose / observation |
|---|---|---|
| `main` | `7766b856adcd0e508fbb4e2dc909a14dd0bbde88` | Current trading/contest and research-loop baseline |
| `ami-stage2-evidence-foundation` | `29c664665b48693be6bd613a8757ec218368ad00` | Stage 2A evidence work plus later Stage 2B preregistration commits |
| `safety/freshness-and-stop-gates` | `85542e8babced8328a2773b489f80c6d2c71407f` | Separate freshness-gate and research-loop stop-switch work |
| `ami-analysis-skills-corrections` | `bd11bd472184501c02ec481f260253896d1ce662` | Corrected analysis-skills package; same commit is in the Stage 2A branch history |
| `ami/analysis-skills-seven-assets` | `05def217bf28f971389c5cf4ce1593137abb7368` | Separate seven-asset analysis-skills line |
| `ami/readonly-analysis-validation` | `3a3248f8e9a6d06e7251bf521fd22f0c73c7b36a` | Separate read-only validation package/workflow |

Branch heads are snapshots, not proof that all their files are integrated into `main`.

### 2.2 Branch divergence

GitHub compare results at the reviewed heads:

| Comparison (base → head) | Result | Head ahead | Head behind | Merge base |
|---|---:|---:|---:|---|
| `main` → `ami-stage2-evidence-foundation` | diverged | 6 | 259 | `5c5b50d6d30304703bb08f695785865937ac06ee` |
| `main` → `safety/freshness-and-stop-gates` | diverged | 31 | 84 | `e7f51fae264243270a8a3ef06bbf829a8be3d3b3` |
| `ami-stage2-evidence-foundation` → `safety/freshness-and-stop-gates` | diverged | 206 | 6 | `5c5b50d6d30304703bb08f695785865937ac06ee` |

The safety branch had merged a then-current `main` snapshot in commit `d6c02cfe5398fc953cbb0ebb65ae78d20eeeef47`, but that synchronisation predates the current `main` head. It is not current with today's main.

The latest inspected `main` commits are automated `research update` commits. The latest commit's changed files are generated H1 bar files and `research/out` reports/population files, not a new source-code implementation. This demonstrates active generated-output churn; it does not prove that every one of the 259 commits on the main side is output-only.

## 3. Stage 2A evidence foundation — preserve as a coherent unit

Primary implementation commit:
- `be918ca1c9eb53b6dc2ff0b7c25523fc95aa4128`
- Commit message: `Ami Stage 2A: point-in-time ledger, trade records, freshness gate, spread audit, doctor verdict fix`
- Stage 2A branch head: `29c664665b48693be6bd613a8757ec218368ad00`

### 3.1 Files and behaviour identified

| File / area | Existing contribution | Integration note |
|---|---|---|
| `research/ledger.py` | Append-only JSONL evidence ledger; sequence, previous-hash and content-hash verification; duplicate, future-time and chronology protections | Preserve as the evidence backbone; do not replace with a new ledger |
| `research/features.py` | Causal EMA20/50, Wilder ATR14/RSI14, efficiency ratio and trailing-median state features | Preserve causal/truncation contract; later reconcile feature definitions with shared AMI market-intelligence interface |
| `research/freshness.py` | Per-instrument fresh/stale/unknown/unavailable classification and coverage summaries | Prefer its per-instrument information model as the basis for broad-market coverage; calendar remains inferred, not broker-verified |
| `research/spreadinfo.py` | Correctly distinguishes an old reference snapshot from a measured spread at decision time | Preserve its honesty rules; no historical spread is invented |
| `research/trade_records.py` | Idempotent paper-shadow decision → entry → exit records, point-in-time features, freshness and cost assumptions | Preserve no-authorisation wording and never label reconstructed/late records as contemporaneous |
| `research/backtest.py` | Optional per-trade detail recording; stated to preserve existing return values | Integrate only with the existing equivalence tests and limitations retained |
| `research/paper.py` | Adds ledger reconciliation and freshness reporting without changing the forward-trade CSV contract | Preserve existing leaderboard and paper behaviour; reconcile with current main before porting |
| `research/doctor.py` | Removes misleading “trade-worthy candidate” verdict and reports “NO PROVEN EDGE” where screening flags are not evidence | Preserve the corrected wording and screening/evidence distinction |
| `research/tests/test_stage2a.py` | Tests ledger integrity, duplicate/future/clock protections, causal truncation, spread semantics, freshness, record idempotency and doctor wording | Test file exists; this review did not execute it |

The Stage 2A evidence note explicitly states that:
- bars are bid-only;
- the available bid/ask data are one reference snapshot without per-quote timestamps;
- historical spread at decision time is not available;
- the backtest spread assumption is modelled, and swap/slippage/commission are not fully modelled;
- the freshness calendar is inferred rather than broker-verified;
- the ledger records forward observations from the point the feature is available and does not invent a historical ledger.

Those limitations must travel with the code. The ledger is an evidence-integrity improvement; it does not upgrade the underlying cost model or prove a strategy edge.

### 3.2 Stage 2A branch integration risks

The Stage 2A branch also contains corrected analysis-skills code and later Stage 2B preregistration documents. Do not assume every file in the branch belongs in one integration batch.

The analysis-skills package in this line describes seven reference instruments including GBPJPY and SPX. That is not identical to AMI's currently approved initial universe (NAS100, US500, US30, XAUUSD, GBPUSD, EURUSD and WTI). Symbol mappings and scope must be reconciled; do not silently substitute one instrument for another.

The Stage 2A branch's research code is not an operational AMI scanner, Goldilocks selector or trading manager. It remains supporting evidence infrastructure.

## 4. Safety/freshness branch — retain ideas, reconcile semantics

Relevant head:
- `85542e8babced8328a2773b489f80c6d2c71407f`
- Safety-specific workflow commit history includes the synchronisation commit `d6c02cfe5398fc953cbb0ebb65ae78d20eeeef47`.

### 4.1 Freshness gate

Files identified:
- `research/freshness_gate.py`
- `research/search.py`
- `research/doctor.py`
- `research/paper.py`
- `research/tests/test_freshness_gate.py`

The gate requires a non-empty universe and requires every enabled instrument to be explicitly fresh. If any instrument is stale, unknown, unavailable or malformed, the gate blocks the entire research operation. Search, doctor and paper invoke the gate before loading their universe. Tests cover empty-universe failure, all-fresh pass, non-fresh blocking, malformed status and prevention of downstream universe loading when blocked.

**Material design conflict:** Stage 2A's `freshness.py` retains per-instrument statuses and its paper ledger skips only the affected non-fresh instrument/strategy pairs while reporting them. The safety branch's global all-fresh gate can stop the whole universe because one instrument is stale.

For AMI's broad-market ambition, a single unavailable instrument should not silently disappear, but it should not automatically prevent unrelated fresh instruments from being assessed either. The eventual AMI design should:
- report the full expected universe and each instrument's status;
- block the decision scope that depends on stale/unknown data;
- preserve coverage gaps in the report;
- reserve a whole-system stop for a genuine global integrity/operational failure or a separately approved policy.

Do not merge the global all-fresh gate unchanged into the AMI scanner or market-wide opportunity pipeline. A narrower per-instrument/per-decision-scope gate should be designed and tested first. This is a design recommendation, not an implementation instruction.

### 4.2 Research-loop STOP guard

The safety branch adds a job-start check for `research/STOP`, skips collection and analysis when its content is `stop`, and prevents the self-chain/commit steps while stopped. Current `main` checks the stop value only before chaining the next cycle, not before the current job's collection and analysis steps.

No `research/STOP` file was found on the inspected `main`, Stage 2A or safety branch snapshots. In the safety workflow, a missing file is treated as an empty value and therefore does not activate the stop state.

This is a potentially useful operational safeguard, but it changes workflow behaviour. Keep it as a separate proposed change requiring explicit owner approval; do not include it automatically with the evidence-ledger integration.

### 4.3 Safety test workflow and result

The safety branch includes `.github/workflows/safety-tests.yml`, scoped to pushes on that safety branch when `research/**` or the workflow itself changes. It runs:

`python -m pytest -q research/tests`

GitHub Actions returned a completed **success** result for the safety branch head. This is evidence that the isolated safety-branch test workflow completed successfully at that snapshot. It is not evidence that the same code passes on current `main`, nor that the branches can be merged without conflict.

No test suite was run as part of this WP-0 review.

## 5. Current main and workflow considerations

Current main:
- `7766b856adcd0e508fbb4e2dc909a14dd0bbde88`

The current `research-loop.yml`:
- runs on a schedule and through workflow dispatch;
- runs the existing research unit-test command before its collection/analysis steps;
- refreshes H1 data through the existing cTrader collector and daily Alpha Vantage context step;
- runs doctor, strategy search and paper leaderboard work;
- commits `research/data` and `research/out`;
- self-dispatches the next cycle.

The workflow itself describes this as paper research only and separate from the contest bots. The latest inspected main commit is generated research output. At the time of this review, GitHub also returned in-progress workflow runs for `research-loop` and `bot-all`; this review did not start, stop, cancel or modify either. The user's demo contest workflows are not the target of this integration review and must not be disabled or altered as a side effect.

**Integration hazard:** merging an older branch snapshot or committing its generated `research/out` and data files over current main could overwrite newer results. The integration should be source-selective and should not reset, force-push or roll back current main.

## 6. Recommended integration sequence — only after owner approval

### Step A — Freeze the integration specification, not the live system
1. Create a new working branch from the then-current `main` head.
2. Record the exact base SHA and confirm no generated data/output is being reset.
3. Keep the existing main branch and contest workflows untouched.
4. Do not merge either old branch wholesale.

### Step B — Port Stage 2A as a source-level package
1. Port the ledger, causal features, freshness classifier, spread-information model and trade-record reconciliation as one reviewed package.
2. Port the compatible `backtest.py`, `paper.py` and `doctor.py` changes after reconciling against the then-current main files.
3. Preserve current `research/out` and `research/data`; do not import historical snapshots from the feature branch.
4. Reconcile corrected analysis-skills package changes separately, including the seven-instrument scope and report contract.
5. Keep the Stage 2A evidence note and test files with the implementation.

### Step C — Reconcile safety features separately
1. Design the freshness policy around per-instrument/per-decision-scope reporting, not the global all-fresh block.
2. Retain tests for empty, stale, unknown, unavailable, malformed and partially fresh universes.
3. Review the STOP guard as a distinct workflow change and confirm the intended owner control, file semantics and recovery behaviour.
4. Keep the isolated safety test workflow branch-specific until an owner-approved integration plan determines its target and triggers.

### Step D — Test only under a separately approved task
If the owner authorises tests after source integration, use offline/unit tests first. The approved test plan must state the exact branch and commit, commands, expected scope, dependencies and whether any test can access network, credentials, providers, broker or order paths. No provider, data-collection, broker or trading action is needed to run the intended unit tests; this must be verified from the test suite before execution.

A successful unit-test run proves only the tested software behaviour. It does not validate strategy edge, market recognition, Goldilocks suitability or execution readiness.

### Step E — Independent review and owner decision
Before merging into `main`, obtain an independent source review, inspect the exact diff, confirm generated files are preserved, review test results and limitations, and obtain explicit owner approval. A feature branch, successful CI run or written plan does not authorise a merge.

## 7. Items deliberately kept out of this integration batch

- Stage 2B regime-recognisability and timeframe preregistration documents: retain as separate research records. The current master research register says the Stage 2B outcome is exploratory/unverified and no replacement statistical method is approved.
- M5 work: remains closed; the preregistration itself says no M5 files were present at its baseline and prohibits synthesising M5 from slower bars.
- Any new regime study, candidate search, backtest campaign or statistical validation: requires pre-registration and explicit owner approval.
- Any new data collection, provider, subscription or quote-history capture: requires explicit owner approval.
- Any changes to contest bots, trading strategies, risk limits, schedules, workflows, broker access or order paths: outside this read-only review and require separate authorisation.
- Day Trader Skill code: no wholesale copy. Selected ideas remain reference-only; any reused code must retain applicable MIT notices and provenance.

## 8. Owner decisions required before implementation

1. **Integration base:** approve creating a new integration branch from the then-current `main` and selectively porting Stage 2A source changes?
2. **Freshness policy:** approve a per-instrument/per-decision-scope design, with whole-system stop reserved for global failures, rather than importing the safety branch's all-universe gate unchanged?
3. **STOP guard:** approve a separate workflow-change proposal for the research-loop job-start stop switch?
4. **Analysis-skills scope:** approve a separate reconciliation of the corrected seven-asset package against the current seven-instrument AMI universe before integration?

No answer is presumed by this document.

## 9. Review record and non-claims

- AMI planning repository: `joemoney888/ami-analysis-skills`
- Planning branch: `ami-master-plan-skills-integration`
- Canonical master plan read at: `00debee971f71eac1fbd7f72f599e5794a2b2e71`
- Trading repository: `joemoney888/bot-contest`
- Main head inspected: `7766b856adcd0e508fbb4e2dc909a14dd0bbde88`
- Stage 2A head inspected: `29c664665b48693be6bd613a8757ec218368ad00`
- Safety branch head inspected: `85542e8babced8328a2773b489f80c6d2c71407f`
- Read-only review only. No tests were run. No code, data, workflow, configuration, branch or commit in `bot-contest` was changed. No provider, broker or account was accessed. No collection, backtest, candidate search, paper-trading action, order or live-trading action was initiated.
