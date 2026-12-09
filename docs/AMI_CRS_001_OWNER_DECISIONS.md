# AMI-CRS-001 v1.2 — Consolidated Owner Decisions and Final Errata Record

**Date:** 9 December 2026  
**Status:** Owner-approved in principle; detailed owner decisions and errata remain outstanding  
**Specification:** [AMI-CRS-001 v1.2](AMI_CRS_001_v1_2.md)  
**Specification blob reviewed:** `3af93fb8313fa2583afedd85190505c8f3fc4a51`  
**Master plan:** [AMI Master Plan](AMI_MASTER_PLAN.md)  
**Master-plan commit:** `1027d4e85e5be928bc1e2cee96f2aad64615c27a`  
**Repository:** `joemoney888/ami-analysis-skills`  
**Branch:** `ami-master-plan-skills-integration`

> This is a decision and review record. It does not amend v1.2 itself and does not grant implementation, integration, research, data-collection, prospective-capture, broker or trading authority.

## 1. Independent review outcome

| Reviewer | Verdict |
|---|---|
| GLM | `READY_FOR_OWNER_DECISIONS` |
| ChatGPT | `READY_FOR_OWNER_DECISIONS_WITH_TRACKED_LIMITATIONS` |
| Claude | `READY_FOR_OWNER_DECISIONS` |

**Consolidated conclusion:** v1.2 is substantively sound and should progress to owner decisions. A complete new specification review cycle is not recommended unless material contradictory evidence emerges.

This conclusion does not mean that the implementation is compliant or that every acceptance test has passed.

## 2. Common findings

All three reviews broadly support:

- R1–R19 as the core remediation structure.
- Evidence classification and provenance controls.
- Durable, cumulative trial accounting.
- Protection against holdout leakage and repeated consultation.
- Independent ledger verification.
- Statistical calibration without prematurely approving a particular method.
- Explicit owner control over integration and prospective capture.
- Separation of research evidence from actual trading execution.

AMI remains **Artificial Money Intelligence**, an intelligent trading management system. This specification is one supporting evidence-integrity component, not the AMI product definition. The canonical [AMI Master Plan](AMI_MASTER_PLAN.md) remains the shared authority for AMI's purpose, architecture, priorities and roadmap.

## 3. Required specification errata

The following amendments should be tracked before implementation is considered. They do not require renumbering R1–R19.

| Ref | Required clarification |
|---|---|
| R2 | Include a holdout feasibility and statistical power assessment before fixing the holdout epoch and observation budget. |
| R3 | Test 6 must report what cannot be reconciled from capped historical population outputs; it must not imply complete historical reconciliation is possible. |
| R5 | Define the permitted state-transition graph, including whether `censored_at_data_end` may later become `completed` when the full outcome window becomes available. |
| R8 | Specify the mathematical form of the calibration tolerance, its margin and replication requirements before calibration runs. |
| R12 | State the literal STOP marker path: `research/STOP`. |
| §9.1 | Make the complete expected-result and data-type matrix a required deliverable before implementation authorisation. |
| §0 / review metadata | Identify the work as serving master-plan Phase 0. |
| §8 | Explicitly include the canonical-repository decision: `bot-contest` versus `ami-analysis-skills`. |
| §11 | Preserve I2 and I4 as unresolved until their original wording and exact coverage can be checked. |

These are tracked amendments, not permission to edit code or alter repository protections.

## 4. Confirmed implementation defect — I1 / R13

**Location:** `joemoney888/bot-contest/research/paper.py`  
**Branch:** `safety/freshness-and-stop-gates`  
**Reviewed tip:** `85542e8babced8328a2773b489f80c6d2c71407f`

Claude and ChatGPT independently found that the blocked freshness path opens and rewrites:

- `out/leaderboard.md`
- `out/forward_trades.csv`

It therefore destroys the previous last-known-good evidence instead of preserving it.

**Required outcome:**

1. Blocked assessments preserve existing canonical evidence byte-for-byte.
2. Block status is recorded separately.
3. Existing valid evidence remains available.
4. Synthetic acceptance tests demonstrate preservation.
5. End-to-end blocked, stopped, fresh and genuine-error cases are tested before integration.

**Status:** Confirmed outstanding defect in the reviewed safety-branch version. GLM's earlier claim that this defect had already been fixed is not supported by the file inspected by the other two reviewers.

This is an implementation issue, not a reason to discard the specification. The current branch must be rechecked before any future implementation or integration decision.

## 5. Additional repository and governance decisions

Add the following to the owner-decision record:

- Confirm which repository is canonical for each AMI component: `bot-contest` or `ami-analysis-skills`.
- Decide how the symbols/configuration refresh issue is to be handled.
- Decide whether obsolete branches should be retained, archived or retired.
- Keep any `path-guard.yml` amendment as a separate, explicit governance decision.
- Require fresh verification of branch tips, compatibility and workflow permissions before integration.

These are decisions to be recorded, not changes authorised by this document.

## 6. Original 19 owner decisions

All remain open unless explicitly decided by the owner.

1. **R1:** Maximum permitted holding period and segmentation/embargo policy.
2. **R2:** Fixed holdout epoch, consultation budget and verification-replay rules.
3. **R3/R14:** Registry adoption date, legacy reconciliation and cutover.
4. **R4:** Timestamp schema, external anchor mechanism, storage location, cadence and responsible actor.
5. **R6:** Prospective capture activation date, frozen epoch, instruments and timeframes.
6. **R7:** Fixed cost stress-scenario set and two-times-spread arithmetic convention.
7. **R8:** Statistical method, calibration tolerance, null families and approval criteria.
8. **R9:** Eventual minimum evidence floor and ESS estimator.
9. **R10:** Similarity metric and threshold.
10. **R11:** Freshness/calendar provenance versioning and explicitly defined instrument universe.
11. **R12:** Blocked-cycle workflow behaviour and STOP observability.
12. **R13:** Permitted-claims matrix.
13. **Integration:** Approved route, branch strategy and any repository-protection governance proposal, including I5.
14. **Stage 2B:** Whether and when its separate research may be considered.
15. **Quote collection:** Whether future bid/ask or execution-cost collection may be proposed.
16. **R4/R6:** Single-writer mechanism and prospective-capture activation epoch.
17. **R3/R8:** Canonical fingerprint representation, cumulative denominator and validated effective-trial treatment.
18. **R11/R12:** Policy for remaining ungated manual analysis entry points and STOP marker ownership/semantics.
19. **I3/I5:** Acceptance of the completed workflow inventory and any proposed narrowly scoped governance route.

No reviewer may make these decisions on the owner's behalf. Each decision must eventually be recorded with owner, date, scope and explicit approval status.

## 7. I2 and I4 traceability

- **I2:** GLM supplied a proposed mapping to per-instrument gating investigation under R11. The original exact wording has not been recovered in the supplied specification record.
- **I4:** GLM reported that this concerned remediation test coverage. Claude could not verify the original wording or acceptance criteria independently.

Neither should be marked definitively closed merely because a reviewer proposes a plausible mapping.

The original source wording should be supplied if available. Otherwise, retain both as explicitly unresolved historical traceability items.

## 8. Statistical feasibility warning

Claude's estimates suggested that detecting small average effects could require hundreds or thousands of independent trades. Those figures are illustrative, not approved sample-size requirements.

Before fixing the holdout design, require a feasibility assessment that considers:

- Expected effect size.
- Outcome variability.
- Dependence between trades.
- Overlapping exposures.
- Realistic costs.
- Available observation volume.
- Statistical power and minimum detectable effect.

An unassessable candidate must not be presented as a failed strategy or a proven edge. No statistical method, threshold or sample-size rule is approved by this review record.

## 9. Evidence and review provenance

The v1.2 specification blob reviewed is:

`3af93fb8313fa2583afedd85190505c8f3fc4a51`

GLM and Claude independently reported the same file SHA-256:

`1996f1774c00584815c5af0066c280ab12ee842fef91144d2f7d58a2bcef470d`

An earlier ChatGPT report gave a different SHA-256 and did not independently substantiate its calculation. The matching GLM/Claude value is recorded here as **reported by those reviewers**, not as a fresh independent calculation in this document. The Git blob identifier above is the stable source identity used for the review.

The canonical master-plan commit used in the review record is:

`1027d4e85e5be928bc1e2cee96f2aad64615c27a`

Claude did not read the governance, architecture, skills catalogue or research register. Its master-plan consistency assessment was therefore limited to the master plan itself.

No new tests, experiments or data collection were performed as part of these three reviews.

## 10. Approval boundaries

The following are separate permissions:

**A. Specification approval**  
Agreement that AMI-CRS-001 defines the required evidence-integrity controls.

**B. Implementation approval**  
Separate permission to modify code, tests, workflows or repository files.

**C. Integration approval**  
Separate permission to port, cherry-pick, merge or otherwise integrate changes into an approved destination.

**D. Research and data approval**  
Separate permission for experiments, backtests, candidate searches, provider calls or prospective capture.

**E. Trading approval**  
Separate permission for broker connectivity, automated execution or live trading.

Approval of A does not imply approval of B, C, D or E.

## 11. Common master-plan instruction

Every future AMI handover to GLM, Claude or ChatGPT must include the same canonical master-plan reference:

- Repository: `joemoney888/ami-analysis-skills`
- Branch: `ami-master-plan-skills-integration`
- File: `docs/AMI_MASTER_PLAN.md`
- URL: https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_MASTER_PLAN.md

The receiving AI must read it first, report the exact commit used, follow the shared AMI direction and report conflicts rather than creating a competing architecture.

## 12. Recommended next milestone

The owner has approved the v1.2 direction in principle, with the amendments and unresolved items in this record retained. The next milestone is to work through the detailed owner decisions below/above. Do not restart the general review cycle unless a material contradiction or new evidence emerges.

After those owner decisions are recorded, prepare a separate implementation proposal with:

- Exact files and repositories affected.
- Required acceptance tests.
- Test data and permitted write locations.
- Implementation sequence.
- Dependencies and rollback approach.
- Explicit approval boundaries.

**Final status:** Owner-approved in principle on 9 December 2026. The detailed owner decisions and tracked errata are still outstanding. This does not authorise implementation, integration, experiments, data collection, prospective capture, broker connectivity or trading.

## 13. Owner decision record

**Decision:** APPROVED IN PRINCIPLE.

**Date:** 9 December 2026.

**Scope:** The owner accepts the overall AMI-CRS-001 v1.2 direction and agrees to proceed to detailed owner decisions, with the amendments and unresolved items in this document retained as tracked work.

**Not included:** This decision is not approval of every unresolved technical parameter, not closure of I2 or I4, and not implementation, integration, research, data-collection, prospective-capture, broker or trading authorisation.


## 14. Owner decision — repository responsibilities and code-development skill

**Decision:** APPROVED on 9 December 2026.

The owner approves the following division of responsibility:

| Repository | Canonical responsibility |
|---|---|
| `ami-analysis-skills` | AMI master plan, architecture, governance, specifications, research/analysis skills and AI development skills that guide work on AMI. |
| `bot-contest` | Trading-system implementation: trading rules, strategy code, research/evidence implementation, tests and related software. |

This division does not make the repositories independent projects. Both serve the same AMI master plan and must not develop competing AMI architectures or objectives.

### Trading-rule code-development skill

The owner specifically approves the architectural requirement that `ami-analysis-skills` contain a specialist skill for developing and extending trading rules in `bot-contest`.

The intended skill should guide an AI contributor to:

1. Read the canonical AMI master plan and relevant governance/specifications before work.
2. Understand the existing trading-system architecture and rule interfaces in `bot-contest`.
3. Design a proposed rule with explicit hypothesis, market conditions, entry, exit, invalidation, costs and risk assumptions.
4. Implement approved rule changes in the appropriate `bot-contest` code location.
5. Add or update tests and preserve traceability to the rule version and originating specification.
6. Run only the tests and research explicitly authorised for that task.
7. Report changed files, branch and commit, tests, evidence, limitations and any unresolved risks.

### Mandatory controls

- The skill is a development-time tool; it is not itself an autonomous trading strategy or runtime execution permission.
- It must not write to `bot-contest`, create commits or open integration changes unless the task has explicit implementation authorisation.
- Work should be isolated on an approved feature branch; no direct changes to protected/default branches.
- It must not silently activate, promote or deploy a new trading rule.
- Strategy evaluation, evidence requirements, risk approval, integration and any broker/execution authority remain separate gates.
- Every handover must include the canonical AMI master-plan reference and report the exact commit used.
- If existing code conflicts with the master plan or the proposed rule cannot be implemented safely, stop and report the conflict rather than inventing a parallel architecture.

**Scope of this decision:** Approval of repository responsibilities and the requirement/design direction for the development skill. It does not authorise implementing the skill, changing `bot-contest` code, running experiments, collecting data, integrating branches, changing trading configuration or enabling execution.
