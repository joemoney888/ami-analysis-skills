# AMI Market Knowledge Catalogue v0.3 — Consolidated Amendment Specification

**Document type:** Owner-review specification; consolidated independent-review findings  
**Status:** DRAFT FOR OWNER REVIEW — NOT APPROVED FOR CATALOGUE AMENDMENT  
**Date:** 9 December 2026  
**Target:** `docs/AMI_MARKET_KNOWLEDGE_MASTER_CATALOGUE.md`, currently working draft v0.2  
**Repository:** `joemoney888/ami-analysis-skills`  
**Branch:** `ami-master-plan-skills-integration`  
**Canonical master plan:** `docs/AMI_MASTER_PLAN.md`  
**Master-plan branch:** https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_MASTER_PLAN.md  
**Exact master-plan branch commit used for this consolidation:** `19ba323045a3a6aa54a89a7dbd5e9f0dd2f1c59c`  
**Master-plan file blob SHA at that commit:** `fcbbc3ae34f05292db5ae8af93d08513ada34690`  
**Catalogue v0.2 commit reviewed:** `19ba323045a3a6aa54a89a7dbd5e9f0dd2f1c59c`

---

## 1. Purpose and decision requested

This document consolidates the independent reviews of Market Knowledge Master Catalogue v0.2 by Claude, GLM and GPT-6 into one traceable amendment proposal.

It is intended to be the **single review target** for all three reviewers before the owner decides whether to approve a v0.3 catalogue amendment.

The requested decision is whether to:
1. accept, amend, defer or reject each proposed amendment;
2. resolve the explicit owner decisions in Section 7, or leave them open with a documented interim state; and
3. authorise a later, separate documentation change to the catalogue.

**No catalogue amendment is authorised by this document.** The existing v0.2 catalogue remains unchanged until the owner explicitly approves the selected amendments.

## 2. Authority, scope and boundaries

AMI means **Artificial Money Intelligence**. It is intended to become an intelligent, automated trading management system. Market knowledge, research and evidence controls serve the system's ability to scan markets, understand behaviour, discover and select suitable opportunities, manage trades and protect capital.

The canonical master plan is the shared authority for AMI purpose, architecture, priorities and approval boundaries. Every reviewer must read it first, report conflicts, and record the exact commit used.

### In scope
- Consolidating review findings and resolving duplicate recommendations.
- Proposing precise catalogue amendments and acceptance tests.
- Identifying owner decisions, dependencies and facts requiring code/repository verification.
- Improving traceability between review findings and proposed changes.

### Out of scope
- Editing the v0.2 catalogue or publishing v0.3.
- Implementing code, changing `bot-contest`, or changing any trading rules.
- Auditing or modifying risk-management or learning-loop code.
- Running experiments, backtests, candidate searches, data collection or provider refreshes.
- Selecting data providers, subscribing to services, connecting brokers or changing trading configuration.
- Approving strategies, paper trading, order placement or live/autonomous trading.
- Drafting the deferred AMI philosophy.

A reviewer may identify what needs auditing, but must not claim existing code is functional without inspecting the relevant implementation and tests.

## 3. Review inputs and consolidated position

| Reviewer | Reported verdict | Main contribution |
|---|---|---|
| Claude | `REQUIRES_TARGETED_AMENDMENTS` | Strong statistical controls, causal definitions, forecast resolution, lifecycle consistency, family mapping and shared pivot confirmation. |
| GLM | `READY_FOR_OWNER_APPROVAL_WITH_TRACKED_LIMITATIONS` | Data-feasibility labels, source and instrument registers, and cross-market opportunity selection; plus operational coverage recommendations. |
| GPT-6 | `REQUIRES_TARGETED_AMENDMENTS` | Consolidated statistical, operational, catalogue-structure and opportunity-selection requirements. |

### Shared conclusions
- Retain the six-layer architecture. No major restructure is proposed.
- Keep the catalogue broad, expandable and clear that inclusion is not proof of edge or permission to trade.
- Improve the mapping between the A–X families and the six layers.
- Make data feasibility, source limitations and approved-universe boundaries explicit.
- Strengthen conditional-edge / Goldilocks search controls and daily forecast/review discipline.
- Define one consistent candidate template and lifecycle vocabulary.
- Define how opportunities are compared across instruments and strategies.
- Inspect existing risk and learning work before proposing duplicate components.
- None of the reviews authorises implementation, research, data collection or trading.

### Important limits of the reviews
- Claude's `bot-contest` inspection was limited and did not establish that the named functions are correct or safe. No full risk audit was completed.
- GLM did not inspect `bot-contest` code.
- GPT-6 did not inspect `bot-contest` code.
- No reviewer ran new backtests, experiments or market-data collection for this review.
- Review statements about existing code are leads for verification, not verified acceptance evidence.

## 4. Priority 1 — proposed amendments

These are the consolidated high-priority items. IDs are stable references for owner decisions and reviewer comments.

### P1-01 — Decision-time market-state definitions and AMD/Power of Three

**Source:** Claude H1; GPT-6 H1; catalogue owner requirements.

**Problem:** A market-structure label such as Accumulation, Manipulation and Distribution (AMD / Power of Three) can become retrospective if phases are identified using later price movement. A label that looks convincing after the move is not necessarily identifiable in real time. The word “manipulation” can also imply deliberate intent that price data alone cannot establish.

**Proposed change:**
- Separate observable, decision-time state definitions from retrospective outcome labels.
- Define what is observable at each decision time, the confirmation delay, invalidation and permitted data.
- Use neutral observable internal terminology where appropriate; retain AMD / Power of Three as a recognised alias or conceptual lineage.
- Record the Wyckoff relationship without asserting equivalence.
- Specify causal null/comparison models where an AMD hypothesis is evaluated: matched-volatility random-walk behaviour, random times, shifted sessions and random entries using the same exits and costs.
- Predefine session windows, sweep/confirmation rules, timezone and DST handling.
- Count all tested variants and account for time-varying transaction costs.

**Acceptance test:** A reviewer can classify each state using only information available at that timestamp; no future bar changes a prior label; confirmation lag is explicit; all variants and null models are enumerated before any future test; no wording claims intent from price data alone.

### P1-02 — Conditional-edge / Goldilocks search governance

**Source:** Claude H2; GPT-6 H2; owner hypothesis.

**Problem:** Searching for conditions in which a strategy works is itself a multiple-testing process. Selecting favourable conditions after observing outcomes can create a false conditional edge.

**Proposed change:**
- Treat the full condition search as a registered family of trials.
- Count strategy candidates, indicators/features, thresholds/ranges, timeframes, sessions, instruments, filters, combinations and trade-management parameters.
- Define condition labels using information available before the decision.
- Compare with condition-matched baselines, not only the unconditional strategy average.
- Test whether performance differs by condition using an explicit interaction test.
- Report sample size, event count, uncertainty and minimum detectable effect (MDE) for each condition.
- Preserve untouched out-of-sample and forward evaluation.
- Retain negative, inconclusive and abandoned candidates in the trial record.

**Acceptance test:** The proposed catalogue text explains why conditional selection is subject to multiplicity; a future study cannot be called confirmatory without a registered search space, trial count, matched baseline, interaction test, adequate condition-level sample/MDE and untouched validation.

### P1-03 — Daily forecast specification and resolution

**Source:** Claude H3; GPT-6 H3; master-plan daily intelligence cycle.

**Problem:** Daily market forecasts and reviews cannot be scored fairly if claims, horizons, confidence, invalidation and resolution rules are vague or changed after the outcome.

**Proposed change:**
Each forecast claim should record:
- instrument and market;
- directional or behavioural claim;
- forecast horizon and resolution timestamp;
- conditions required and invalidation;
- confidence or probability where meaningful;
- baseline against which it is scored;
- predeclared resolution rule and source;
- data snapshot/provenance and model/rule version;
- publication timestamp and session/timezone definition.

Stale or incomplete data must produce `NOT ASSESSED`, not a pass, fail or silently inferred result. Preserve the original forecast unchanged before recording its evaluation.

**Acceptance test:** A forecast can be resolved by an independent reviewer without interpreting the author's intent or changing the rule after the event; stale/missing inputs result in `NOT ASSESSED`; original and resolved records remain linked and immutable.

### P1-04 — Controlled learning loop and missed-opportunity classification

**Source:** Claude H4; GPT-6 H4; master-plan learning requirements.

**Problem:** Daily reviews can turn hindsight into strategy changes. “Missed opportunity” can also be assigned after a move without proving that AMI could have recognised and acted on it at the time.

**Proposed change:**
- Daily reviews generate diagnostic findings and hypotheses, not direct edits to active strategies.
- Route each improvement idea through a versioned hypothesis/trial registry and applicable approval/evidence gates.
- Evaluate proposed changes on untouched data and/or properly governed forward observations.
- Define a causal missed-opportunity rule: the opportunity must have been observable at the time, within the approved universe, detectable by the stated capability, and actionable within risk/operational constraints.
- Distinguish strategy failure, strategy coverage gap, scanner/data coverage gap, recognition/decision gap, valid safety block, and hindsight-only apparent opportunity.
- Preserve the existing learning loop in `bot-contest`; do not create a competing loop before auditing it.

**Acceptance test:** A daily review cannot directly change active rules; every proposed change has a traceable hypothesis and approval path; an apparent missed trade is not counted unless it meets predeclared decision-time and actionability criteria.

### P1-05 — One canonical candidate template and lifecycle vocabulary

**Source:** Claude H5; GPT-6 H5; GLM additional recommendation on consistent templates/statuses.

**Problem:** The catalogue and related specifications use overlapping or inconsistent templates and status terms. Terms such as `paper-validated` can overstate what was actually observed, and lifecycle states do not map cleanly to the evidence/CRS framework.

**Proposed change:**
- Define one canonical candidate/strategy knowledge record, with required fields and explicit optional fields.
- Define one lifecycle vocabulary and map it to the applicable CRS evidence/outcome states.
- Include, as distinct states where appropriate: proposed, specified, exploratory, paper/shadow observed, validated (with validation scope stated), approved, active, paused, decaying, rejected and retired.
- Remove or qualify ambiguous terms such as `paper-validated`.
- Make clear that evidence status, owner approval, operational status and trading authority are separate dimensions.
- Reconcile the catalogue's §5, §9.9, §9.11 and related templates/status lists.

**Acceptance test:** Every template and status reference in the catalogue resolves to one canonical definition; no status implies approval or trading authority; a candidate's evidence, lifecycle and permission state can be represented without contradiction.

### P1-06 — Shared causal swing/pivot confirmation standard

**Source:** Claude H6; GPT-6 H6.

**Problem:** RSI divergence, harmonic patterns, Elliott/Wyckoff structures, head-and-shoulders and market-structure shift/break labels can all depend on swing points. Different confirmation rules or retrospectively moving pivots can create look-ahead or repainting.

**Proposed change:**
- Define a shared causal swing/pivot concept, including left/right confirmation requirements, timestamp of first knowability, confirmation lag, invalidation and handling of equal highs/lows.
- Require dependent models to reference the shared definition or explicitly justify a different one.
- Distinguish provisional from confirmed pivots.
- Prohibit historical signal rewriting after later bars arrive, except through an explicit versioned correction record.

**Acceptance test:** Given a fixed bar sequence, pivot availability timestamps are deterministic; no dependent signal is emitted before the pivot is knowable; adding future bars does not silently rewrite previously emitted decisions.

### P1-07 — A–X family-to-layer mapping and taxonomy hygiene

**Source:** Claude H7; GPT-6 H7; GLM AM-01; GLM additional taxonomy recommendation.

**Problem:** The A–X family list is broad, but lacks a single mapping that connects each family to the six layers, component type, mechanism and feasibility. Some concepts overlap or appear in more than one family without a clear primary home.

**Proposed change:**
Create one mapping row for every A–X family and AMD, with:
- primary layer and any secondary layer;
- component type (concept, model/setup, signal, filter, execution method, risk method, portfolio method or complete strategy);
- underlying mechanism tags;
- aliases and related/overlapping families;
- data-feasibility label;
- current evidence/lifecycle status.

Identify duplicate or overlapping entries (including the previously noted M/R overlap) and distinguish legitimate cross-listing from duplicate definitions. Do not delete useful knowledge merely to force a single category.

**Acceptance test:** Every A–X family and AMD appears exactly once in the mapping index; all have a primary layer, component type and feasibility label; aliases and overlaps are explicit; no family is silently dropped.

### P1-08 — Data feasibility, source register and instrument/venue register

**Source:** GLM AM-01, AM-02, AM-03; GPT-6 data-feasibility and owner-decision findings; Claude H7 and corrections.

**Problem:** A concept may be theoretically relevant but impossible to measure reliably for a particular instrument, venue or historical period. The catalogue does not yet provide a complete, approved source and instrument foundation.

**Proposed change:**
- Before creating either register, inspect existing records and infrastructure (including, for example, `bot-contest/research/DATA_SOURCES.md`) and extend an existing record where it is suitable; do not create a competing register unnecessarily.
- Populate or extend registers only from existing documented information available during an authorised read-only review. No provider call, new data collection, subscription, connection, refresh or verification request is authorised by this amendment.
- Apply a per-family/per-feature feasibility label, with scope and reason: available and verified, partially available, proxy only, unavailable, unknown, or not approved.
- Add a data-source register recording provider/source, fields, instrument coverage, venue/market, historical start/end, granularity, timestamp semantics, known gaps, licensing/permission status, costs and verification date.
- Add an instrument/venue register recording instrument identity, venue, product type, contract/CFD specification, trading hours/calendar, timezone, tick/lot/value, volume semantics, costs and approval status.
- Unknown or unapproved entries remain explicitly `UNKNOWN` / `NOT YET APPROVED`; do not infer approval from availability.
- Distinguish direct observations from proxies and modelled estimates (for example, spot-FX VWAP proxies and GEX estimates).

**Acceptance test:** Every A–X/AMD family has a feasibility state; every asserted source or instrument field has provenance and verification status; unknowns remain visible; no unapproved provider, instrument or data collection is represented as approved.

### P1-09 — Cross-market and cross-strategy opportunity comparison/selection

**Source:** GLM AM-04; GPT-6 H8; master-plan core capability 6.

**Problem:** AMI must compare opportunities across instruments and strategies, but the catalogue does not yet describe how candidates are ranked, compared or rejected consistently.

**Proposed change:**
Define the required decision framework and inputs, without prematurely choosing a final scoring formula. It must account for:
- expected opportunity and uncertainty;
- reward, risk, realistic costs and execution quality;
- evidence strength and strategy suitability to current conditions;
- candidate duplication, correlation and conflicting direction;
- existing positions, aggregate exposure and available risk capacity;
- instrument/session availability and data quality;
- reasons selected, rejected, deferred or blocked;
- distinction between no qualifying opportunity, incomplete coverage and safety/operational block.

**Acceptance test:** A future design can compare unlike candidates using explicit common fields and explain its ranking/rejection; missing critical inputs cannot produce a falsely precise rank; portfolio/risk constraints can veto a candidate independently of its score.

### P1-10 — Review traceability and scope reconciliation

**Source:** GPT-6 M8; Claude corrections; GLM review recommendations.

**Problem:** The v0.2 catalogue states that it incorporates consolidated reviewer findings more comprehensively than the traceable evidence supports. Section 7's capability list is less complete than §9.11, and some definitions/templates are inconsistent across sections.

**Proposed change:**
- Add a review disposition matrix: accepted, partly accepted, deferred, rejected, or already covered, with rationale and source reviewer.
- Correct blanket claims that all review findings have been incorporated.
- Reconcile the capability lists in §7 and §9.11 with the master plan's ten core capabilities.
- Cross-reference canonical definitions instead of repeating inconsistent copies.
- Record unresolved disagreements and owner decisions.

**Acceptance test:** Every material review recommendation has a disposition and destination; catalogue capability summaries do not omit master-plan capabilities; no statement claims full incorporation without a traceable mapping.

---

## 5. Priority 2 — additional amendments

These are useful supporting amendments. They should be included in v0.3 where they fit without turning the catalogue into a detailed implementation specification. If owner scope or document size requires staging, retain them in a tracked follow-on list.

### P2-01 — Reward-to-risk notation

**Source:** GPT-6 M1; Claude correction.

Use (k) (or another unambiguous symbol) for the reward multiple and reserve (R) for the initial risk unit. Include a worked example showing risk amount, stop distance, target distance and realised R-multiple.

**Acceptance test:** No formula uses (R) ambiguously for both risk unit and reward multiple.

### P2-02 — Risk-of-ruin, loss streaks and drawdown distributions

**Source:** Claude medium findings; GPT-6 M2; GLM additional recommendations.

Add knowledge coverage for probability and severity of loss streaks, drawdown distribution, risk of ruin, exposure concentration and compounding effects. Do not invent or approve account limits; those are owner decisions and risk-policy work.

**Acceptance test:** Catalogue explains required measures and assumptions and distinguishes descriptive risk analysis from approved account controls.

### P2-03 — Volume and VWAP semantics by market

**Source:** Claude corrections; GPT-6 M3.

Clarify that spot FX has no single consolidated central volume feed. Tick volume and venue-specific volume are proxies/partial views. VWAP and anchored VWAP definitions must identify the volume source and market scope.

**Acceptance test:** No spot-FX VWAP or volume statement implies a universal consolidated tape where none exists.

### P2-04 — Event, rollover, fixing and low-liquidity conditions

**Source:** GPT-6 M4; GLM news/low-liquidity recommendations.

Add explicit coverage for scheduled events, market opens/closes, rollovers, fixings, holidays, thin liquidity, spread widening and abnormal execution conditions.

**Acceptance test:** The catalogue identifies these as context/risk dimensions and does not treat a calendar label as a deterministic price signal.

### P2-05 — Order types and order lifecycle knowledge

**Source:** GLM additional recommendations; GPT-6 M5.

Cover market, limit, stop, stop-limit, OCO, GTC/GTD, partial fills, rejection, cancellation, modification, slippage and the distinction between broker-side and system-managed stops. This is knowledge coverage, not permission to connect to a broker or execute orders.

**Acceptance test:** Lifecycle concepts and failure states are represented; no text implies an order capability is implemented or authorised.

### P2-06 — Session calendar, timezone and DST authority

**Source:** Claude H1/H3; GLM additional recommendations; GPT-6 M6.

Define the need for an authoritative session/calendar source, timezone, DST transitions, holidays, early closes, exceptional closures and a safe fallback when session status is unknown. Exact London/New York session definitions remain an owner decision.

**Acceptance test:** Session-dependent knowledge has explicit timezone/calendar semantics and cannot silently assume fixed UTC offsets year-round.

### P2-07 — Scanner coverage and news-intelligence quality

**Source:** Claude medium findings; GPT-6 M7; master plan.

Add measurable coverage expectations: approved universe coverage, timeframe coverage, stale/unavailable instruments, alert deduplication, news-source attribution, publication/event latency, point-in-time archive and correction handling.

**Acceptance test:** A future scanner/news design can report what it did and did not cover; missing coverage cannot be mistaken for a market with no opportunity.

### P2-08 — Independent risk-veto precedence

**Source:** GPT-6 M9; GLM operational recommendations; master plan.

Clarify that opportunity ranking and strategy suitability cannot override independent account/risk protection. Risk may PASS, BLOCK or return INSUFFICIENT-EVIDENCE under a separately owner-approved policy. Do not specify or activate limits here.

**Acceptance test:** A high-ranked candidate cannot override a risk block or missing critical account state.

### P2-09 — Continuous scanning and scheduled reporting relationship

**Source:** GPT-6 M10; master-plan scanner and daily-report requirements.

Clarify that continuous scanning is the intended capability; scheduled pre-open/close reports are checkpoints and summaries, not substitutes for coverage between them. If continuous scanning is unavailable, report the actual sampling window and coverage gap.

**Acceptance test:** No description equates four daily reports with continuous market scanning.

### P2-10 — Additional operational and model coverage

**Source:** GLM additional recommendations; Claude medium findings; GPT-6 lower-priority items.

Include concise knowledge entries or cross-references for:
- volume spread analysis (VSA), ZigZag (with causal/non-repainting caveat), round-number effects and market internals;
- bounded re-entry and re-entry risk;
- analog/day-type classification;
- payoff shape, convexity and tail exposure;
- FX options/volatility products, REITs, freight, power and carbon markets as possible future knowledge domains, subject to owner-approved universe and data feasibility.

**Acceptance test:** New entries are clearly labelled as knowledge coverage, not approved strategy, data availability or research authority; unsupported domains remain `UNKNOWN` / `NOT APPROVED`.

---

## 6. Priority 3 — deferred or optional

These items should not delay the core v0.3 amendment unless the owner chooses otherwise:

1. More detailed machine-readable schema for catalogue records.
2. Expanded taxonomy for specialist products and niche market internals beyond the minimum mapping in P1-07.
3. Additional advanced conditional-market and machine-learning method catalogue.
4. Detailed strategy-specific statistical methods beyond the cross-cutting governance required by P1-02.
5. Extended analog/day-type and payoff-shape taxonomy if P2-10 already provides sufficient initial coverage.

Deferral does not mean rejection. Each item should remain visible in the follow-on register with its reason and trigger for reconsideration.

---

## 7. Owner decisions — do not infer answers

These questions cannot be settled by reviewer preference. Until the owner decides, catalogue text must state the interim limitation rather than invent an approved scope.

| ID | Decision required | Options / considerations | Safe interim state |
|---|---|---|---|
| OD-01 | Initial approved instrument and venue universe | Start with a narrow verified set; approve a staged expansion; or define a broader universe. Consider CFDs versus exchange-traded products and instrument-specific contract semantics. | `NOT YET APPROVED`; no implied universe. |
| OD-02 | Approved data sources and fields | Name sources and permitted fields, or approve a read-only feasibility inventory first. Consider history, granularity, timestamp quality, costs, licensing and refresh permissions. | `UNKNOWN / NOT APPROVED`; no new collection/provider. |
| OD-03 | London and New York session definitions | Define the exact event meant by each “open” (cash, futures, FX, broker session or another reference), timezone and DST/calendar authority. | Do not hard-code an assumed open or UTC offset. |
| OD-04 | Opportunity comparison rollout | Compare all approved markets/families from the outset, or stage by instrument/market/family while measuring coverage gaps. | Design for cross-market comparison; operational universe remains unapproved. |
| OD-05 | Initial venue/product coverage | Decide whether the first catalogue release is instrument-agnostic or explicitly scoped to verified venue/product mechanics. | Describe generic concepts separately from instrument-specific feasibility. |
| OD-06 | Risk and learning code audit authority | Separately authorise a read-only audit of existing `bot-contest` risk/account-protection and learning-loop code, including scope and branch. | No audit claim; no code change. |
| OD-07 | Daily forecast confidence format | Decide whether confidence is qualitative, numeric probability, calibrated probability, or claim-specific. | Record uncertainty honestly; do not imply calibrated probabilities. |

The owner may answer only some questions. Partial decisions must be recorded as partial; unanswered items remain open.

---

## 8. Repository/code verification required before design claims become implementation facts

These are verification tasks, not permissions to modify code.

### RV-01 — Existing risk and account protection
Perform a separate read-only audit of `bot-contest` before designing new risk components. Map existing implementations and tests for position sizing, 1R, stops/targets, break-even/trailing, cost-in-R, daily loss stops, kill switches, exposure limits and drawdown metrics. Verify function behaviour and failure paths, not just filenames or docstrings. Identify gaps only after mapping existing work.

### RV-02 — Existing learning and improvement loop
Inspect the existing loop in `bot-contest`: inputs, decision/trade records, review/postmortem, hypothesis creation, candidate registry, evaluation, approval, promotion/retirement and safeguards against direct active-rule changes. Extend existing architecture rather than create a competing loop.

### RV-03 — Existing scanner/news capabilities
Check actual implementation and tests before assigning a status. The master plan currently describes scanners and news/event intelligence as not started; any status change requires code/evidence.

### RV-04 — Existing strategy lifecycle and shared market primitives
Inspect actual registry, scoring, swing/pivot, strategy and evidence interfaces before proposing new abstractions. Claude reported filenames and parameter names, but did not establish full functional correctness.

### RV-05 — Existing data-source, instrument and calendar inventory
Perform a read-only inventory of existing data-source, instrument/venue and session-calendar records or infrastructure in `bot-contest`. Report the exact files/configuration inspected, what is documented or configured, known limits and gaps, and what is explicitly approved versus unknown or not approved. Do not call providers, collect or refresh data, change configuration, or infer approval from a feed or symbol being present.

**Verification report acceptance:** exact repository, branch and commit; files and functions inspected; tests actually run (if separately authorised); verified capabilities; partial/unverified capabilities; gaps; failure behaviour; and explicit statement of what was not inspected. No code change is part of these audits.

---

## 9. Corrections and consistency checks to apply if v0.3 is approved

The following editorial/technical consistency checks should accompany the approved amendment set:

1. Reconcile all template and lifecycle references, particularly §5, §9.9 and §9.11.
2. Reconcile the catalogue's capability summary with the ten core capabilities in the master plan.
3. Resolve the inconsistent or ambiguous formula notation for R and reward multiple.
4. Clarify spot-FX volume/VWAP limitations and label proxies.
5. Ensure harmonic/Fibonacci tolerance bands, parameter ranges and other variants are included in trial accounting where evaluated.
6. Ensure all session-dependent material states timezone and DST handling.
7. Ensure data-feasibility labels distinguish direct data, proxy, modelled estimate, unavailable, unknown and not approved.
8. Ensure no lifecycle/evidence term implies owner approval or execution permission.
9. Ensure all accepted, deferred and rejected review findings appear in a disposition matrix.
10. Preserve the six-layer architecture and existing A–X family content unless an explicit owner-approved change says otherwise.

---

## 10. Acceptance criteria for the consolidated reviewer pass

Claude, GLM and GPT-6 should each independently review **this specification**, not restart a general review of v0.2.

A reviewer should:

1. Read the canonical master plan first and record the exact commit SHA used.
2. Read this consolidated specification in full.
3. Check whether each source review finding is represented, correctly deduplicated and assigned an appropriate priority.
4. Identify any material omission, contradiction, false claim or unnecessary requirement.
5. Check that each proposed amendment has a testable acceptance criterion.
6. Check that owner decisions are genuinely owner decisions and have not been silently decided by the document.
7. Check that the specification does not authorise code, research, data collection, providers, broker access, paper/live trading or deployment.
8. Check consistency with the v0.2 catalogue and master plan.
9. Return findings against the stable IDs (P1-xx, P2-xx, OD-xx, RV-xx), with exact proposed wording where a correction is needed.
10. State whether the specification is ready for owner decision, needs targeted correction, or has a material blocker.
11. For a pre-circulation review, separately state whether it is ready for the other independent reviewers. This readiness statement does not replace or alter the standard verdict.

Reviewers must not edit the catalogue, run experiments, audit or modify trading code, or treat this review request as implementation authority.

### Required reviewer response format
- Reviewer and date.
- Exact master-plan commit and catalogue commit read.
- Verdict: exactly one of `READY_FOR_OWNER_DECISION`, `TARGETED_CORRECTIONS_REQUIRED`, or `MATERIAL_BLOCKER`.
- For a pre-circulation pass, separately state whether the specification is ready for the other independent reviewers.
- Missing/incorrect findings, by stable ID.
- Proposed additions or removals, with rationale and acceptance test.
- Owner decisions that remain open.
- Confirmation of read-only scope and work not performed.

A reviewer disagreement is not automatically a defect. Explain the substantive difference and leave the decision to the owner where appropriate.

---

## 11. Review traceability matrix

| Finding group | Claude | GLM | GPT-6 | Consolidated destination |
|---|---|---|---|---|
| AMD causal state, null models, terminology | H1 | — | H1 | P1-01 |
| Conditional-edge / Goldilocks multiplicity and validation | H2 | ML/overfitting recommendations | H2 | P1-02 |
| Daily forecast claim resolution and scoring | H3 | — | H3 | P1-03 |
| Controlled learning and hindsight-safe missed opportunities | H4 | — | H4 | P1-04 |
| Canonical template and lifecycle statuses | H5 | template/status recommendation | H5 | P1-05 |
| Shared swing/pivot confirmation | H6 | — | H6 | P1-06 |
| A–X mapping, aliases and taxonomy | H7 | taxonomy recommendations | H7 | P1-07 |
| Per-family feasibility, data sources, instrument register | H7/corrections | AM-01, AM-02, AM-03 | feasibility/owner decisions | P1-08 |
| Cross-market opportunity selection | — | AM-04 | H8 | P1-09 |
| Review traceability and section consistency | corrections | — | M8 | P1-10 |
| R notation | correction | — | M1 | P2-01 |
| Risk-of-ruin and drawdown | medium | risk recommendations | M2 | P2-02 |
| Spot-FX volume/VWAP | corrections | — | M3 | P2-03 |
| Events, rollover, liquidity | medium | news/low-liquidity | M4 | P2-04 |
| Order lifecycle | — | order-management recommendation | M5 | P2-05 |
| Session calendar and DST | H1/H3 | session recommendation | M6 | P2-06 |
| Scanner/news coverage | medium | news/scanner recommendations | M7 | P2-07 |
| Independent risk veto | — | operational coverage | M9 | P2-08 |
| Continuous scanning vs scheduled reports | — | — | M10 | P2-09 |
| VSA, ZigZag, round numbers, internals, extra domains | — | additional knowledge | lower priority | P2-10 / §6 |
| Code verification | limited filename/docstring inspection | not inspected | not inspected | §8 |

---

## 12. Master-plan and reviewer commit reconciliation

The following commit references distinguish the preparation baseline from the commit that contains this specification:
- Repository: `joemoney888/ami-analysis-skills`
- Branch: `ami-master-plan-skills-integration`
- Baseline branch commit used to prepare the specification: `19ba323045a3a6aa54a89a7dbd5e9f0dd2f1c59c` (the parent commit of the specification commit).
- Specification file commit: `5a840e5171f65599649c9242f1a7a188590112da`.
- Branch head when this correction pass began: `5a840e5171f65599649c9242f1a7a188590112da`.
- Master-plan file blob SHA: `fcbbc3ae34f05292db5ae8af93d08513ada34690`.
- Catalogue v0.2 file blob SHA: `d4aee89c28b647884e558e93085e2bcac4c3b9cc`.

For this GPT-6 independent review and correction pass, the master plan was read at branch commit `5a840e5171f65599649c9242f1a7a188590112da`; its file blob SHA is unchanged from the baseline recorded above. Claude's latest review also records `5a840e51…`. The GLM review summary available for this consolidation does not establish an exact master-plan commit SHA. Each reviewer must record the exact master-plan commit actually read.

The master plan is a moving branch reference. The exact commit recorded by each reviewer, not merely the branch name or URL, is the reproducibility reference.

---

## 13. Approval record — intentionally blank

No amendment has been approved by inclusion in this document.

| Decision | Owner response |
|---|---|
| Approve P1-01 to P1-10 | Pending |
| Approve P2-01 to P2-10 | Pending |
| Defer/reject any listed items | Pending |
| Resolve OD-01 to OD-07 | Pending |
| Authorise separate read-only audits RV-01 to RV-05 | Pending |
| Authorise v0.3 catalogue editing after review | Pending |

**Current authority:** Consolidated specification drafting and independent review only. The v0.2 catalogue remains unchanged. No code, research, data collection, broker, paper-trading or live-trading authority is granted.

---

## 14. Mandatory handover reference for all AMI reviewers

Every reviewer and future AMI handover must begin with the canonical master plan:

- Repository: `joemoney888/ami-analysis-skills`
- Branch: `ami-master-plan-skills-integration`
- File: `docs/AMI_MASTER_PLAN.md`
- Link: https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_MASTER_PLAN.md

Read it first, treat it as shared authority for AMI's purpose, architecture, priorities and roadmap, report any conflict rather than silently diverging, and record the exact master-plan commit SHA used.

AMI remains an Artificial Money Intelligence trading management system. This catalogue is supporting knowledge architecture—not the end product.
