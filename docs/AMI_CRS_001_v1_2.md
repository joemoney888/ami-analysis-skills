# AMI-CRS-001 v1.2

## Consolidated Remediation and Evidence Integrity Specification

**Status:** Draft for owner decisions — final independent consistency review required  
**Date:** 9 December 2026  
**Repository context:** \`joemoney888/bot-contest\`  
**Specification home:** \`joemoney888/ami-analysis-skills\`  
**Reviewers:** GLM, Claude, ChatGPT  
**Supersedes:** AMI-CRS-001 v1.1  
**Authority:** Review and owner-decision preparation only. No implementation, integration, research, data collection, prospective capture, broker connection or trading activity is authorised.

---

## 0. AMI governing context and common master plan

AMI means **Artificial Money Intelligence**. It is intended to become an intelligent automated trading management system. Research, testing and evidence controls are supporting capabilities, not the end product.

The canonical AMI master plan is:

- Repository: \`joemoney888/ami-analysis-skills\`
- Branch: \`ami-master-plan-skills-integration\`
- File: \`docs/AMI_MASTER_PLAN.md\`
- URL: https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_MASTER_PLAN.md

Every future handover to GLM, Claude or ChatGPT must instruct the reviewer or contributor to read this master plan first, treat it as the common authority for AMI purpose, architecture, priorities and roadmap, report the exact master-plan commit used, and flag conflicts rather than silently changing direction.

This specification governs evidence integrity for research capabilities within that wider AMI system. It must not redefine AMI as a research-only project.

## 1. Purpose and governing principles

AMI-CRS-001 defines the controls required before AMI can produce defensible research evidence.

Its purpose is not to produce a positive trading result. Its purpose is to determine honestly whether a candidate has a reproducible, statistically defensible edge after realistic costs and appropriate controls.

The governing principles are:

1. No result may influence selection or promotion without being accounted for.
2. No holdout observation may silently become training or validation evidence.
3. No incomplete trade may be represented as a completed outcome.
4. No historical reconstruction may be presented as prospective observation.
5. No modelled cost may be described as measured execution cost.
6. No freshness or data-quality failure may silently become a valid research result.
7. No blocked process may destroy previously valid evidence.
8. No statistical method, sample threshold or promotion rule is approved merely because it produces favourable results.
9. Historical evidence must be preserved, but its limitations must remain visible.
10. Implementation, integration, experiments and data collection require separate explicit owner authorisation.
11. The system must account for every attempted evaluation, including failed, rejected, interrupted and duplicate evaluations, under the accounting rules defined here.
12. A safety block must not be misreported as a research failure or a successful assessment; its state and reason must be separately observable.
13. Post-discovery simulation is not automatically prospective evidence. Evidence class depends on how and when the observation was captured, not on the label assigned by a report.
14. AMI should actively search for trading opportunities as a future system capability, but this evidence specification does not authorise forced trades, bypassing risk controls or any execution.

## 2. Scope and restrictions

This specification covers R1–R19 and the cross-cutting controls C-1–C-12, together with the retrieved C1/I1–I5 findings and the workflow, integration and statistical requirements below.

It does not authorise:

- Code changes, commits, branches, pull requests or merges in \`bot-contest\`.
- Changes to \`main\`, \`path-guard.yml\` or repository protections.
- New experiments, candidate searches, backtests or research runs.
- New market-data collection or provider calls.
- Activation of prospective capture.
- Changes to freshness policy, trading configuration or execution settings.
- Stage 2B, M5/M15 or market-structure research.
- Broker connections or live trading.
- Changes to the separate \`joemoney888/index\` repository.
- Integration or cherry-picking of Stage 2A or safety-branch work.
- Changes to scheduled workflows or STOP behaviour.

These require explicit owner decisions and, where appropriate, separate written implementation approval. Reviewer agreement, a specification's acceptance criteria, or a proposed integration sequence does not constitute that approval.

## 3. Evidence classes

Every result must carry exactly one primary evidence class:

- \`historical_reconstruction\`
- \`simulated_backtest\`
- \`paper_shadow\`
- \`prospective_observation\`

The classes must not be treated as interchangeable.

Train, validation, holdout and out-of-sample are dataset or evaluation attributes, not separate evidence classes. Statistical status and outcome state are also separate dimensions.

### 3.1 Legacy records and post-activation recording failures

Add \`legacy_unverified\` as a special legacy-only classification outside the four primary classes.

Rules:

- A record may be classified \`legacy_unverified\` only where it predates the formally recorded adoption/cutover point and its required provenance cannot be established.
- The classification boundary is rule-based: a record is pre-adoption only if its creation/evaluation time and the formally recorded adoption epoch establish that it predates cutover. A simple aggregate count is not a substitute for this membership rule.
- It must never be used for new research records.
- It must never be aggregated with the four primary evidence classes.
- It does not imply that the historical record is invalid; it means its evidence provenance cannot be established to the required standard.
- Original records must be preserved. Use companion annotations rather than silently rewriting historical evidence.
- Every published legacy count must identify the source commit, UTC snapshot timestamp and counting rule. Until a complete reconciliation exists, label the count as a lower bound or otherwise qualified estimate.
- A record created on or after the formal adoption/cutover point for which a ledger record is required but absent is **not** \`legacy_unverified\`. It is a recording/integrity failure or missing evidence and must be surfaced as such. It must not be downgraded to legacy status to conceal a post-adoption failure.

**Acceptance tests**

1. A pre-adoption record with unknown provenance is displayed as \`legacy_unverified\`.
2. A new record attempting to use \`legacy_unverified\` is rejected.
3. Reports never combine it with the four primary evidence classes.
4. Historical records remain available and traceable after annotation.
5. The same pre-/post-adoption classification rule is applied consistently at the cutover boundary.
6. A post-adoption evaluation that lacks a required ledger record is reported as an integrity/recording failure, not \`legacy_unverified\`.
7. A published legacy count includes source commit, UTC snapshot time, counting rule and lower-bound/qualification status.
8. Synthetic pre- and post-activation fixtures produce the expected distinct classifications.

## 4. Remediation packages

### R1 — Leakage-free research segmentation

Research segments must not allow trade outcomes to leak across train, validation and holdout boundaries.

The chosen boundary policy must be explicit, versioned and recorded in the research manifest.

Purge and embargo must be based on a defined maximum permitted holding period. That maximum must be defined before the embargo can be calculated. The boundary convention (inclusive/exclusive endpoints, timestamp precision and treatment of trades exactly on a boundary) must be explicit.

**Acceptance tests**

- Exact embargo-boundary test, including off-by-one cases.
- Cross-timeframe consistency test: the same trade must receive consistent segment attribution in every relevant timeframe view.
- Tests for trades crossing segment boundaries.
- Test that the selected policy and version are recorded in the manifest.
- Test that the maximum holding period is defined before embargo calculation.
- Test that no outcome interval crosses into a segment used to fit or select the candidate.
- Test that timestamp precision and inclusive/exclusive boundary semantics are deterministic.

The owner must decide the maximum holding period and boundary policy.

### R2 — Fixed holdout and observation-consumption controls

Holdout observations must belong to a fixed, declared epoch.

Ranking and candidate selection must not access holdout partitions.

Define two separate operations:

- \`consultation\`: a new use of holdout observations, which consumes the relevant observation budget.
- \`verification_replay\`: an audit rerun referencing an existing consultation, which is idempotent and does not consume the observations again.

A verification replay must use identical code, inputs and data versions. Any material change creates a new consultation. Replay identity must refer to the original consultation and preserve its identifier.

Observation identity must be canonical so that re-keying cannot disguise reuse.

**Acceptance tests**

1. An identical verification replay leaves the consumption ledger unchanged.
2. A changed input, code version or dataset creates a new consultation.
3. An exhausted holdout cannot be consulted again.
4. Ranking code cannot access holdout partitions through the data layer.
5. Re-keying identical observations does not create new independent observations.
6. A verification replay references the original consultation and cannot create a second consumption event.
7. A replay with changed code, input, configuration or data is rejected as a replay and must be registered as a new consultation.
8. Observation identity remains stable under deterministic canonicalisation.

Holdout consumption events must be recorded in the R4 ledger.

### R3 — Durable append-only trial registry

Every evaluated research trial must be recorded before its result can influence ranking, selection or promotion.

Distinguish:

- \`hypothesis_id\`: the candidate or genome identity.
- \`evaluation_id\`: the candidate evaluated against a particular dataset, window, code version and research configuration.

The registry must record attempted, failed, rejected, duplicate, interrupted and completed evaluations. Failed trials must not disappear from the denominator. A unique-trial count and an evaluation-attempt count must be reported separately.

Define a canonical trial fingerprint using, at minimum:

- Candidate/genome identifier.
- Template identifier.
- Parameters.
- Instrument universe.
- Timeframe.
- Data-window identifiers.
- Data hashes.
- Code commit.
- Search-space version.

Canonicalisation must use a deterministic representation, including sorted fields and stable parameter serialisation. The fingerprint must use at least 128 bits of collision resistance; a full cryptographic digest is preferred. A 32-character hexadecimal prefix is the minimum acceptable representation only if its collision properties and truncation are justified and documented. Do not use a 40-bit fingerprint for the canonical trial identity.

The fingerprint must be stable across processes. A changed material field must produce a different fingerprint.

The existing trial taxonomy should be retained where suitable: strategy, regime definition, selector, study, feature and other.

The multiple-testing denominator must be cumulative and reset-proof across population/search-space version changes. It must never decrease or reset because a population version increments, a leaderboard is regenerated, a seen-set is truncated or a process restarts. Once integrated, the append-only trial ledger is authoritative for accounted evaluations and unique trial counts; any legacy counter must be reconciled and clearly labelled.

**Acceptance tests**

1. Identical logical trials built in separate processes produce the same fingerprint.
2. Parameter ordering alone does not change the fingerprint.
3. Changing a material parameter changes the fingerprint.
4. A duplicate evaluation cannot silently increase the unique-trial count.
5. A write-ahead trial record exists before the result can influence selection.
6. The registry reconciles against existing historical population outputs.
7. The system distinguishes hypothesis counts, unique trial counts and evaluation-attempt counts.
8. Trial records survive interrupted runs.
9. Trial fingerprints remain stable under deterministic replay.
10. Registry reconciliation identifies missing and unaccounted evaluations.
11. Fingerprints meet the minimum collision-resistance requirement; use a full digest or at least 128 bits.
12. A synthetic corpus of at least three million generated fingerprints has no collision, or an independently justified birthday-bound argument and collision test are supplied.
13. The denominator remains monotonic across restarts, population-version changes and seen-set truncation.
14. Failed, rejected and interrupted attempts remain represented in the evaluation-attempt accounting.
15. A post-adoption result without its required write-ahead record cannot influence selection or promotion.

A storage-volume and retention plan must be completed before adoption.

Registry cutover requires explicit owner approval. The existing hourly research loop must not continue to influence selection outside the registry once the registry becomes mandatory.

### R4 — Ledger integrity and point-in-time validation

The evidence ledger must be append-only, tamper-evident and independently verifiable.

It must define:

- Record sequence.
- Record identifier.
- Content hash.
- Previous-record hash.
- Recorded timestamp.
- Event-specific timestamp semantics.
- Expected ledger existence.
- Duplicate handling.
- Corruption handling.
- Concurrency controls.
- External anchoring.
- Recovery behaviour.
- Canonical serialisation rules.

#### Timestamp definitions

The three timestamps must not be given a single universal ordering without considering the event type.

- \`as_of\`: the event time or decision time the record describes.
- \`knowable_at\`: when the information required for that record first existed.
- \`recorded_at\`: when the record was durably written to the ledger.

For decision records, information used by the decision must have been knowable by the decision time.

Trade-exit records require separate event-specific semantics. A trade-exit outcome may only become knowable after the exit event. The schema must therefore distinguish the time of the exit event from the time at which the completed outcome became knowable and the time it was recorded. The existing Stage 2A implementation writes \`knowable_at_ms\` after \`as_of_ms\` for some trade-exit records. The specification must reconcile this explicitly rather than silently redefining existing fields or rejecting every such record. No universal \`knowable_at <= as_of <= recorded_at\` invariant may be imposed on all event types.

Late and retroactive reconstruction must remain visibly labelled and must not be treated as contemporaneous prospective capture.

#### External anchor

The owner must choose an external anchor mechanism and define:

- What is anchored.
- Where it is stored.
- Who or what updates it.
- Update frequency.
- Verification procedure.
- Expected-ledger state.
- How an unexpectedly empty ledger is detected.

A hash file stored beside the ledger alone does not satisfy external anchoring. Until an external anchor is configured and verified, ledger outputs must be explicitly labelled **unanchored** and must not be described as externally anchored or fully tamper-evident against privileged deletion.

#### Concurrency and recovery

Use a defined single-writer or serialised append discipline. If workflow-level single-writer scheduling is the selected control, document it as the sole permitted writer mechanism and prohibit any other concurrent writer. Otherwise implement and test an exclusive lock or equivalent serialisation.

Define a recovery procedure for torn or incomplete final records. Do not silently discard or rewrite valid history. A recovery action must preserve valid earlier records, record the recovery event and make the affected tail visible.

The verifier must be a separate implementation from the appender. It must not import or reuse the appender's hash-chain verification function or shared verification code. It may share a written format specification and independent test vectors. External anchor comparison is an additional check, not a substitute for independent internal chain verification.

Canonical JSON for the ledger must specify sorted keys, fixed separators, UTF-8/ASCII policy, numeric representation and rejection of non-finite values such as NaN and Infinity.

**Acceptance tests**

1. Independent verifier reproduces the expected hash.
2. Edited records are rejected.
3. Interior deletion is rejected.
4. Tail deletion is detected by comparison with the external anchor.
5. Reordered records are rejected.
6. An unexpectedly empty ledger fails against its expectation record.
7. Concurrent append attempts cannot silently corrupt the chain.
8. Torn-tail recovery preserves valid earlier records and documents the recovery.
9. Timestamp validation follows the event-specific schema.
10. A cross-implementation fixture confirms that two independent implementations agree.
11. The verifier does not import or call the appender's verification implementation.
12. Canonical serialisation rejects non-finite values and produces identical bytes for equivalent records.
13. A ledger expected to exist but absent or empty is a failure, not a clean first run.
14. An output without a configured external anchor is labelled unanchored.
15. Synthetic tests cover valid chains, edited records, reordered records, interior deletion, truncated final line and unexpected empty ledger.

### R5 — Incomplete and censored trade handling

A trade whose full outcome is unavailable must not be represented as a completed trade.

Define and preserve the states:

- \`open\`
- \`completed\`
- \`censored_at_data_end\`
- \`invalid\`
- \`excluded\`

Eligibility must be determined from entry-time information and the availability of the full maximum holding window, not from whether the eventual outcome is favourable.

Every state transition must include:

- Reason code.
- Actor or process.
- Timestamp.
- Relevant trade identity.
- Previous and new state.

Transitions must be append-only. Reason codes must be defined and stable. Reports must reconcile total trade records by state and exclusion reason.

**Acceptance tests**

1. An exclusion without a reason is rejected.
2. Invalid state transitions are rejected.
3. State transitions are auditable.
4. Reports reconcile completed, censored, invalid, excluded and open records.
5. Per-reason counts match the ledger.
6. Full maximum-holding-window eligibility is tested.
7. Deterministic stop/target/time-exit precedence is pinned by tests.
8. Every state transition is append-only and includes actor, timestamp, identity, prior state, new state and reason code.
9. Duplicate reconciliation does not create duplicate transitions.
10. Overlapping trades retain stable trade identities for R10 and exposure analysis.

### R6 — Evidence immutability and prospective capture

A replay of historical bars is not prospective observation.

Separate and record:

- Market event time.
- Source availability time.
- AMI receipt/capture time.
- Decision time.
- Durable recording time.

A late or reconstructed record must be labelled accordingly.

A prospective capture epoch must be declared before capture begins. The activation record must be immutable and must specify the authorised start time, instruments, timeframes, source and capture process. No prospective record may predate the activation epoch or exceed its authorised scope.

A failed or skipped capture after activation is missing evidence, not a reason to backfill a contemporaneous record. Any later reconstruction must be labelled as reconstruction and must preserve the original missing-capture event.

**Acceptance tests**

1. A failed or skipped capture is recorded as missing.
2. A missing capture cannot be silently backfilled and presented as contemporaneous.
3. Frozen entries survive a \`paper.py\` rerun unchanged.
4. Clock-skew tolerance is defined and tested.
5. Capture activation is immutable and precedes every prospective record.
6. A capture failure has a reason and timestamp.
7. A post-activation missing record is reported as a capture/recording failure, not \`legacy_unverified\`.
8. A simulated post-discovery forward replay is classified according to its actual evidence source and is not automatically labelled \`prospective_observation\`.
9. Historical reconstruction, simulated forward results and genuinely prospective observations are reported separately.
10. Prospective scope enforcement rejects instruments or timeframes outside the approved activation record.

The owner must decide the prospective activation date, instrument scope and timeframe scope. No capture is authorised by this specification.

### R7 — Honest execution-cost provenance

Every cost component must be labelled as measured, sourced, estimated or assumed.

The existing snapshot-spread model and its buffer must not be presented as measured historical execution cost.

Reports must disclose limitations including, where applicable:

- Bid-only source data.
- Missing ask-side execution verification.
- Unmodelled commission.
- Unmodelled swap or financing.
- Unmodelled slippage.
- Intrabar fill assumptions.
- Spread snapshot timing and provenance.

Ask-side tests remain conditional until suitable data exists. No new collection is authorised.

The stress scenario set and arithmetic must be fixed before results are inspected. A two-times-spread scenario must state whether the multiplier applies to the full round-trip spread cost or to each side and must show the arithmetic in R units.

**Acceptance tests**

1. A fixed two-times-spread stress scenario recalculates net R with explicit expected arithmetic.
2. Cost-in-R is reported per candidate.
3. Tight-stop sensitivity is reported.
4. The stress-scenario set is fixed before results are inspected.
5. The ask-side limitation remains visible in reports when data is unavailable.
6. Modelled and measured cost fields cannot be conflated.
7. Each component has a provenance label and source/time reference where applicable.
8. Reports distinguish measured execution costs from modelled costs and assumptions.
9. The two-times-spread calculation is tested with hand-calculated fixtures, including round-trip treatment.

The owner must approve the stress-scenario set.

### R8 — Dependence-aware statistical inference

Pooled trade-level t-statistics and the existing \`sqrt(2 ln N)\` threshold must not be treated as approved evidence until a replacement method is independently calibrated.

Calibration must include:

- Independent nulls.
- Serially correlated nulls.
- Cross-instrument correlation.
- Day-clustered trades.
- Strategy-family and clone-heavy candidate dependence.
- Overlapping trades and shared exposure.
- The complete candidate-selection and promotion process.
- False-positive rates with uncertainty.
- Statistical power and minimum detectable effect.

The numerical calibration tolerance must be fixed before calibration runs. Calibration must not be tuned after observing the results to make the method pass.

The denominator used for any multiple-testing correction must be defined, auditable, cumulative and consistent with R3. Nominal candidate count must not be assumed to equal independent hypothesis count. Any effective-trial or dependence adjustment remains exploratory until validated.

**Acceptance tests**

1. Full candidate-selection process is included in null calibration.
2. Clone-heavy candidate families are included.
3. End-to-end promotion false-positive rate is measured.
4. False-rejection uncertainty is reported.
5. MDE and power are reported with assumptions and uncertainty.
6. Dependence scenarios include strategy-family overlap.
7. The method remains exploratory until the owner approves the calibration evidence.
8. The tested-trial denominator is reconciled to the R3 registry and cannot reset or decrease.
9. Calibration includes overlapping exposures and serial/cross-instrument dependence.
10. Calibration tolerance and null families are predeclared before the run.
11. ESS or similarity adjustments are not used as promotion gates until independently validated.

No replacement inference method is approved here.

### R9 — Minimum evidence and unassessable candidates

Do not adopt 30 trades as a final evidence threshold merely because it is present in current code.

The minimum evidence floor must be derived from power, MDE, dependence and the intended claim.

Report both raw sample size and effective sample size.

ESS must remain reported-only until its estimator has been validated through the R8 calibration infrastructure.

The evidence floor must be versioned once approved. Candidates that do not meet the approved evidence requirements must remain unassessable, even if their observed mean or leaderboard position is favourable.

**Acceptance tests**

1. An insufficiently powered candidate is unassessable even if its observed mean is favourable.
2. ESS is validated against synthetic clustered nulls.
3. The evidence floor is versioned.
4. The same evidence produces the same assessment under the same version.
5. A candidate below the approved evidence requirement cannot be promoted.
6. Reports include raw N, ESS, MDE, power assumptions and uncertainty.
7. ESS remains report-only until the owner approves a validated estimator.
8. No fixed 30-trade floor is treated as approved solely because current code uses it.

### R10 — Candidate ranking and duplicate detection

Candidate similarity must be defined before it influences ranking or selection.

Use trade-set overlap as well as candidate/genome similarity. Distinct genomes may produce identical trades; similar genomes may produce materially different exposures.

Define and version the similarity metric and threshold.

Report effective candidate count rather than assuming every evaluated candidate is independent. Stable trade identities from R5 must be used for trade-set overlap.

**Acceptance tests**

1. Similarity is deterministic across runs.
2. Trade-set overlap uses stable trade identities from R5.
3. The similarity threshold is fixed before outcome inspection.
4. Tie-breaking is deterministic.
5. Clone-heavy candidate populations are represented in R8 calibration.
6. Similarity and overlap metrics are versioned and included in the manifest.
7. Ranking reports nominal and effective candidate counts separately.

R10 depends on R5 as well as R1, R2 and R3.

### R11 — Freshness and data-quality controls

Retain all-or-nothing freshness as the initial policy. Do not relax it through implementation.

Freshness and data quality must remain separate assessments.

The instrument universe must be explicitly defined. Instruments lacking quote keys must be surfaced as unavailable with a reason; they must not silently disappear. The expected universe and actual assessed universe must be reconciled on every run.

Calendar provenance must be labelled and versioned per instrument and session:

- Broker-verified.
- Inferred.

The freshness gate and analysis must use the same validated data bytes. The analysis manifest must contain the validated-data hash.

Incomplete bars and invalid, duplicate, conflicting or out-of-order rows must be handled through explicit data-quality rules.

Every relevant analysis entry point must be inventoried and assessed, not just the primary research loop. Each entry point must be classified as freshness-gated, STOP-gated, owner-dispatch-only or not permitted for use until controls exist. A manual entry point must not be silently treated as covered by a workflow gate.

**Acceptance tests**

1. Empty universe fails closed.
2. Missing quote keys are surfaced as unavailable.
3. Universe degradation cannot silently remove instruments.
4. Calendar provenance appears in freshness reports.
5. Inferred-calendar uncertainty is distinguishable from a genuine data gap.
6. Gate and analysis data hashes match.
7. Analysis cannot reload unvalidated original bars.
8. Staleness thresholds and calendar rules are versioned.
9. All relevant workflows and analysis entry points are covered by an inventory.
10. The initial all-or-nothing policy remains intact.
11. Every expected instrument is accounted for as assessed or unavailable with a reason.
12. The manifest binds analysis to the exact validated data hash.
13. Manual and scheduled entry points have an explicit control classification.

Per-instrument gating may be investigated in a separate research note only. It is not authorised for adoption.

### R12 — Safety STOP and workflow controls

Preserve the existing STOP contract and its fail-closed behaviour.

Pin the marker path in the specification. The workflow must not create or remove the marker.

The STOP check must be observable through an auditable log or artifact. It must be checked before dependency installation, provider calls or research work, and again at dispatch time before a subsequent cycle is queued.

#### Blocked-cycle chaining

The workflow must distinguish:

- Success.
- Freshness block.
- Genuine failure.

A genuine error must take precedence over a blocked classification if both occur.

A blocked cycle must:

- End without dispatching another cycle.
- Avoid repeated provider calls.
- Preserve normal pacing.
- Produce an auditable blocked notice.
- Remain distinguishable from a genuine error.

A genuine failure must remain visible as a failure. A dispatch-time STOP re-check must prevent a new cycle from being dispatched if STOP is activated after the initial check.

**Acceptance tests**

1. STOP is checked before dependency installation or research work.
2. STOP check is observable.
3. The marker path is fixed.
4. Success, blocked and genuine-error exit combinations are tested.
5. Dispatch occurs only after success.
6. Blocked outcomes produce a notice and no re-dispatch.
7. Genuine errors produce an error and fail the job.
8. STOP activated mid-run prevents the next dispatch.
9. No provider calls occur during a blocked cycle.
10. The main branch remains unchanged by the safety mechanism.
11. A blocked outcome cannot trigger a rapid repeated research cycle.
12. Normal scheduling/pacing is retained after a block.
13. Error precedence is tested where a cycle has both a block signal and a genuine error.
14. The dispatch-time STOP check is tested independently of the initial job-start check.

### R13 — Honest reporting and verdicts

Reports must distinguish evidence class, statistical status and outcome state.

Use a machine-checkable claims matrix:

\`evidence_class × statistical_status × outcome_state → permitted wording\`

The matrix must prevent unsupported claims such as “trade-worthy” when evidence is insufficient.

A blocked assessment must report \`NOT ASSESSED\`, but must not overwrite evidence files. Blocked status must be written to a separate assessment record containing:

- Status.
- UTC timestamp.
- Block reason.
- Affected instrument groups.
- Relevant data-quality and calendar-provenance details.

The leaderboard and forward-trade evidence must remain byte-identical after a blocked assessment. A blocked path must not truncate, regenerate, replace or partially rewrite last-known-good artifacts. If versioned immutable outputs are used, the canonical last-known-good pointer must remain unchanged.

Reports must disclose raw and effective sample size, MDE/power, cost limitations, exclusions and relevant evidence provenance.

**Acceptance tests**

1. Every evidence/statistical/outcome combination renders permitted wording.
2. An unsupported claim is rejected.
3. Blocked assessment reports \`NOT ASSESSED\`.
4. A blocked assessment does not modify the leaderboard.
5. A blocked assessment does not truncate or rewrite forward-trade records.
6. The separate status record is correct and auditable.
7. Legacy-unverified outputs are clearly distinguished.
8. Cost and power limitations remain visible.
9. Last-known-good files are byte-identical before and after a blocked run.
10. The block reason, UTC time and affected groups are present in the separate assessment record.
11. A blocked assessment cannot replace the canonical last-known-good pointer or publication manifest.

### R14 — Legacy evidence reconciliation

Preserve historical outputs and their provenance.

The reported legacy figure of 2,518,521 must remain labelled unverified unless its provenance can be established. It must not be used as a proven multiple-testing denominator.

The new registry begins at a documented adoption point. Starting at zero does not erase historical selection exposure.

Historical candidates and champions must not silently carry forward as verified candidates. Any new assessment must follow the new preregistered process.

Reconciliation must be performed using companion records, not destructive edits. The legacy membership rule and any snapshot count must be reported separately. A changing legacy counter must not be mistaken for a complete or fixed census.

**Acceptance tests**

1. Existing historical files are preserved.
2. Unverified counts remain labelled unverified.
3. Legacy candidates are not silently treated as newly evaluated candidates.
4. The adoption point is recorded.
5. Reconciliation statements identify their source records and signatory.
6. Legacy records use \`legacy_unverified\` where their provenance cannot be established.
7. Legacy classification uses the pre-adoption membership rule in §3.1, not a fixed count alone.
8. Post-adoption missing ledger records are classified as integrity/recording failures.
9. Every reported legacy snapshot count includes source commit and UTC timestamp.

### R15 — Search-space drift

Search-space definitions must be versioned and included in the research manifest.

This includes templates, parameter ranges and other material candidate-generation rules.

**Acceptance tests**

- Changing a template changes the search-space version or hash.
- Changing a parameter range changes the version or hash.
- Reproduction records identify the exact search-space version.
- The trial fingerprint in R3 includes the search-space version.

### R16 — Universe selection provenance

The instrument universe and its selection rules must be recorded in the research manifest.

**Acceptance tests**

- A run can reconstruct its exact instrument universe.
- Changes in universe membership are recorded.
- Universe changes cannot silently alter candidate comparability.
- Missing or unavailable instruments are explicitly accounted for under R11.

### R17 — Overlapping trades and exposure

Overlapping trades must be identified and reported.

Trade-level independence must not be assumed when positions overlap in time or share material exposure.

**Acceptance tests**

- Synthetic overlapping-trade cases are detected.
- Exposure overlap is reported.
- Statistical calibration includes overlapping exposures.
- Stable trade identifiers permit deterministic overlap reconciliation.

### R18 — Randomness and deterministic reproduction

Record the random seed and relevant randomisation configuration for each stochastic search or evaluation.

**Acceptance tests**

- A recorded seed reproduces the same deterministic candidate-generation sequence under the same environment and inputs.
- Any non-deterministic component is disclosed.
- Reproduction failures are reported rather than silently accepted.
- Environment, dependency and randomisation versions are recorded sufficiently to interpret a reproduction attempt.

### R19 — Cost-in-R distribution

Report cost in R units, not just as an absolute spread or price amount.

Tight stops can make identical monetary costs materially different in R terms.

**Acceptance tests**

- Cost-in-R is calculated and reported per trade and candidate.
- Tight-stop sensitivity is tested.
- Cost distributions are included in candidate reporting.
- Modelled costs remain labelled as modelled.
- Cost provenance labels from R7 are retained in all aggregated distributions.

## 5. Workflow inventory and governance

A read-only inventory must identify all scheduled, chained and analysis-capable workflows.

It must include, at minimum, the previously identified research, options, chart and Alpha Vantage probe workflows, together with any others discovered.

The inventory must identify:

- Workflow/file and branch/commit inspected.
- Trigger.
- Dispatch behaviour.
- Data collection capability.
- Analysis capability.
- Freshness and STOP coverage.
- Commit behaviour.
- Failure and blocked-cycle behaviour.
- Permissions and concurrency/single-writer behaviour.
- Whether it can affect a result, leaderboard, forward-trade record or selection decision.

The retrieved I3 requirement is a specific deliverable, not merely an assumption within R11. Inventory results must distinguish verified facts from unavailable workflow logs or permissions.

The retrieved I5 governance proposal — a narrowly scoped safety pull-request route for required workflow and research files — must be assessed alongside the integration route. It is a proposal for owner decision only. \`path-guard.yml\` must not be changed during specification review. No guard amendment, bypass, temporary weakening or alternate write route is authorised by this specification.

**Acceptance tests**

1. The inventory covers all discovered scheduled and chained workflows and relevant manual analysis entry points.
2. Every inventory entry records the inspected branch and commit.
3. Trigger, dispatch, permissions, data/analysis capability, STOP/freshness coverage and failure behaviour are recorded.
4. Unknown or inaccessible details are marked unavailable, not inferred.
5. The I5 proposal is documented with scope, risks, controls and owner decision required, without changing repository protections.

## 6. Integration and branch compatibility

No wholesale merge of the Stage 2A branch is authorised.

Before any integration proposal:

1. Verify the current main and safety branch tips.
2. Recheck compatibility against current main.
3. Identify the exact files and commits proposed for selective porting.
4. Identify any missing remediation tests.
5. Reconcile the timestamp semantics before porting the ledger.
6. Re-author missing tests where required.
7. Verify workflow-level controls, not only unit tests.
8. Establish the approved repository-protection route.
9. Obtain explicit owner approval.
10. Confirm the integration branch and destination repository for every component; do not assume that a branch can be merged wholesale.
11. Confirm last-known-good preservation and blocked-cycle behaviour in the integrated end-to-end path.

The prior GLM report stated that certain remediation commits and I1/C1/I4 tests inspected in its workspace were not present in the pushed safety branch tip. It also reported an Actions run \`48196079429\` with 42 tests plus 4 subtests. These are review findings tied to the exact branch tips and evidence accessible at the time of that review. They must be rechecked against live repository state before being represented as current verified facts. An inaccessible Actions log must remain a stated limitation; static test structure is not equivalent to direct runtime log evidence.

Integration options, including a reviewed push route or an owner-approved, narrowly time-boxed repository-protection amendment, remain owner decisions. No option is selected here. Any approved protection amendment would require its own scope, approval, audit trail and restoration verification.

**Acceptance tests**

1. Current branch tips and merge bases are recorded at the time of integration review.
2. Proposed commits and exact files are listed; no wholesale Stage 2A merge occurs without separate explicit approval.
3. Path-guard compatibility is verified without modifying the guard.
4. Any required owner-approved guard change is treated as a separate governance decision and implementation authorisation.
5. Timestamp semantics are reconciled before ledger integration.
6. The integration order is explicit: reconcile \`paper.py\` freshness/block behaviour and last-known-good preservation first; add ledger integration only after that path is safe and tested.
7. End-to-end synthetic fresh, blocked, stopped and genuine-error cases pass.
8. Branch synchronization and cherry-pick/port decisions are recorded.
9. No integration action occurs solely because this specification is accepted.

## 7. Statistical and evidence dependencies

The dependency order is:

- R1 requires a defined maximum holding period.
- R2 requires R3 and R4, including canonical observation identity.
- R3 requires R4 and write-ahead recording.
- R4 requires timestamp semantics, anchor and concurrency definitions.
- R5 supplies stable trade identities to R10 and trade-state reconciliation to R13.
- R6 requires R4 and R5.
- R7 requires a fixed stress-scenario set.
- R8 requires corrected splits, holdout controls and trial accounting.
- R9's ESS estimator must be calibrated through R8 before it can gate promotion.
- R10 requires R5 trade identities as well as R1, R2 and R3.
- R11 and R12 must be assessed together.
- R13 depends on the preceding evidence and reporting controls.
- R14 is completed at the registry adoption point and must preserve legacy history.
- R15 and R16 must be included in the R3 trial fingerprint and manifest.
- R17 informs R8 dependence calibration and R10 exposure similarity.
- R18 supports reproducibility of R3 evaluations and R8 calibration.
- R19 depends on R7 cost provenance and must feed R8/R9 reporting where relevant.

No dependency may be bypassed because an implementation appears convenient.

## 8. Owner decisions required

The following decisions remain open. None is decided by reviewer agreement.

1. **R1:** maximum permitted holding period and segmentation/embargo policy.
2. **R2:** fixed holdout epoch, consultation budget and verification-replay rules.
3. **R3/R14:** registry adoption date, legacy reconciliation and cutover.
4. **R4:** timestamp schema, external anchor mechanism, storage location, cadence and responsible actor.
5. **R6:** prospective capture activation date, frozen epoch, instruments and timeframes.
6. **R7:** fixed cost stress-scenario set and two-times-spread arithmetic convention.
7. **R8:** statistical method, calibration tolerance, null families and approval criteria.
8. **R9:** eventual minimum evidence floor and ESS estimator.
9. **R10:** similarity metric and threshold.
10. **R11:** freshness/calendar provenance versioning and the explicitly defined instrument universe.
11. **R12:** blocked-cycle workflow behaviour and STOP observability.
12. **R13:** permitted-claims matrix.
13. **Integration:** approved route, branch strategy and any repository-protection governance proposal, including I5.
14. **Stage 2B:** whether and when its separate research may be considered.
15. **Quote collection:** whether any future bid/ask or execution-cost collection may be proposed.
16. **R4/R6:** single-writer mechanism and prospective-capture activation epoch.
17. **R3/R8:** canonical fingerprint representation, cumulative denominator and any validated effective-trial treatment.
18. **R11/R12:** policy for remaining ungated manual analysis entry points and STOP marker ownership/semantics.
19. **I3/I5:** acceptance of the completed workflow inventory and any proposed narrowly scoped governance route.

No reviewer may convert an open owner decision into implementation permission. Decisions must be recorded with owner, date, scope and explicit approval status.

## 9. Acceptance and completion

The specification is ready for owner decisions only when:

- Every R1–R19 requirement is objectively testable.
- Every C-1–C-12 finding is represented or explicitly resolved.
- Retrieved C1 and I1–I5 requirements have an explicit coverage mapping.
- All timestamp and fingerprint definitions are complete.
- Every acceptance test has an expected result and identified data requirement.
- Synthetic tests are distinguished from tests requiring historical files or future prospective data.
- Statistical calibration requirements are measurable and predeclared.
- Workflow-level safety requirements are included.
- Integration dependencies and missing tests are explicit.
- Unavailable evidence remains labelled unavailable.
- The specification is version-controlled and its exact commit and SHA-256 are recorded.
- The independent reviewers have checked the same exact version and master-plan commit.

Implementation readiness is a separate decision after owner decisions and independent review.

### 9.1 Acceptance-test execution classification

Every test must be labelled as one of:

- **Synthetic:** uses generated fixtures only; no network, provider calls or live data collection.
- **Existing evidence:** reads already-collected, immutable repository evidence only.
- **Prospective:** requires future capture after separately authorised activation.
- **Operational/integration:** requires workflow, repository or runtime environment.
- **Owner decision:** cannot be passed until a named owner choice is recorded.

Each test record must state the expected pass/fail result, required fixture or evidence, whether it is destructive, and the permitted write location. Tests under this specification must default to synthetic fixtures or existing stored evidence, write only to temporary directories or an explicitly approved evidence branch, and must not make network/provider calls. Any exception requires separate explicit owner approval.

## 10. Final governing rule

Until evidence provenance, point-in-time validity, trial accounting, statistical calibration, data quality and reproducibility are established, AMI must report results as uncertain, exploratory, failed or unassessable as appropriate.

It must not describe a candidate as a proven edge merely because it has a positive backtest, favourable t-statistic, high leaderboard rank or a large historical trial count.

This specification authorises review and owner-decision preparation only. It does not authorise implementation, integration, experiments, data collection, prospective capture or trading.

## 11. Consolidated finding coverage map

This section makes the review findings traceable to normative requirements. The C/I labels refer to the consolidated review findings supplied with the v1.1 review record; they do not replace the original R numbering.

| Finding | v1.2 location | Resolution |
|---|---|---|
| C-1 — legacy provenance | 3.1, R14, §8 | Rule-based pre-adoption classification; post-adoption missing records are integrity failures; qualified snapshot counts |
| C-2 — blocked-cycle chaining | R12, §5 | Success/blocked/error distinction, error precedence, no re-dispatch/provider calls, pacing |
| C-3 — last-known-good destruction | R13, §4 | Blocked assessments write separate status records; canonical evidence remains byte-identical |
| C-4 — timestamp semantics | R4 | Event-specific as_of/knowable_at/recorded_at semantics; trade-exit exception made explicit |
| C-5 — instrument universe coverage | R11, R16 | Explicit universe and unavailable-with-reason accounting |
| C-6 — external anchoring | R4 | Owner-defined anchor; interim output explicitly labelled unanchored |
| C-7 — canonical fingerprints | R3, R8 | At least 128-bit identity; cumulative/reset-proof denominator |
| C-8 — consultation vs replay | R2 | Separate operations; replay idempotent and tied to original consultation |
| C-9 — trade-state transitions | R5 | Append-only, reason-coded transitions and reconciled states |
| C-10 — prospective activation | R6, §8 | Immutable activation epoch and owner-defined scope; no activation authorised |
| C-11 — calendar provenance | R11 | Broker-verified/inferred, versioned per instrument/session |
| C-12 — independent verifier | R4 | Separate verifier implementation; no reuse of appender verification logic |
| C1 — blocked-cycle chaining | R12 | Explicit normative workflow behaviour and tests |
| I1 — last-known-good preservation | R13 | Byte-identity preservation and separate blocked assessment |
| I2 — exact source definition not recoverable from the supplied v1.1 text/review extract | Unresolved mapping; R4 contains relevant ledger/timestamp controls, but this is not asserted as the original I2 requirement | Must be checked against the original I2 wording before claiming closure |
| I3 — workflow inventory duty | §5, R11 | Explicit read-only inventory deliverable and acceptance tests |
| I4 — GLM-reported remediation/test item; exact original I4 acceptance wording is not present in the supplied v1.1 text | §6 covers branch re-verification and integration safeguards, but exact I4 coverage remains to be confirmed | Do not claim full I4 closure until its original wording/test is available |
| I5 — narrowly scoped safety PR route | §5, §6, §8 | Governance proposal only; no path-guard change or bypass authorised |

## 12. Amendment and provenance record

### 12.1 Changes from v1.1

This v1.2 draft preserves the v1.1 section structure and R1–R19 numbering while strengthening or clarifying requirements. It is a reconciled amendment, not a claim that all wording is unchanged.

Principal amendments:

- **E1:** legacy classification is based on a pre-adoption rule, not a static count; post-adoption missing ledger records are recording/integrity failures.
- **E2:** canonical fingerprints require at least 128-bit collision resistance; multiple-testing/evaluation accounting is cumulative and reset-proof.
- **E3:** rolling holdout results are not clean independent evidence; historical/rolling backtest, simulated post-discovery forward results and genuinely prospective observations must be distinguished. Only observations captured after an authorised prospective activation epoch can be labelled \`prospective_observation\`.
- **E4:** blocked paths must preserve last-known-good evidence byte-for-byte and write block status separately.
- **E5:** integration mechanics and repository-protection routes remain owner decisions; no guard change, bypass, cherry-pick or integration is authorised.
- **E6:** acceptance tests must be synthetic or use existing stored evidence by default, avoid network/provider calls and use temporary/approved write locations; the single-writer mechanism must be explicit.
- **E7:** independent ledger verification must be a separate implementation and must not reuse the appender's verification code; external anchoring is additional.

Additional safeguards incorporated:

1. Pre-activation legacy evidence is distinguished from post-activation missing required records.
2. Simulated post-discovery forward results are not automatically prospective observations.
3. Integration and repository-protection changes require explicit owner decisions and separate implementation authorisation.
4. The independent verifier must not reuse the appender's verification logic.

Other clarifications strengthen R3 trial accounting, R4 canonical serialisation, R6 capture failures, R7 stress arithmetic, R8 dependence calibration, R11 entry-point coverage, R12 error precedence, R13 immutable publication, workflow inventory, owner decisions and test classification.

### 12.2 Review limitations

The exact v1.1 source is now available in the owner conversation and was used as the normative baseline for this draft. GLM's v1.1 review report itself disclosed that some R-number and C/I mappings had been reconstructed because its earlier workspace did not preserve the full source. Accordingly:

- The coverage map in §11 is a reconciled mapping from the supplied v1.1 text and GLM review findings, not a claim that GLM had a complete word-for-word source comparison at the time. The exact I2 definition and exact I4 acceptance wording are not present in the supplied v1.1 text; their mapping is therefore explicitly unresolved rather than inferred.
- Repository and Actions facts in the GLM report are time-bound and must be rechecked before implementation.
- No acceptance test has been run by creating this specification.
- No implementation, integration, research, data collection or prospective capture has been performed or authorised.

### 12.3 Version identity

The committed file, commit SHA, blob SHA and independently calculated SHA-256 must be recorded after publication. Reviewers must cite the exact commit and file hash they reviewed. This document remains a draft until the owner accepts the specification and resolves the open decisions.
