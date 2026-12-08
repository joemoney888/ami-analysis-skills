# AMI master plan (single source of truth)

AMI = Adaptive Market Intelligence. This file says where the project is, what comes next, and what needs the owner's approval. Other documents: [architecture](AMI_ARCHITECTURE.md), [skills catalogue](AMI_SKILLS_CATALOGUE.md), [research register](AMI_RESEARCH_REGISTER.md), [governance](AMI_GOVERNANCE.md), [changelog](AMI_CHANGELOG.md), [third-party notices](../THIRD_PARTY_NOTICES.md).

Status labels: COMPLETE, IN PROGRESS, EXPLORATORY, AWAITING APPROVAL, NOT STARTED, BLOCKED. A written design is never COMPLETE.

## What AMI is for
AMI should understand the market well enough to know when it has a meaningful opportunity, when it does not, and when to do nothing. It listens to a noisy trading floor and tries to find the few conversations that matter. It does not claim to predict markets. Abstaining is a valid, successful outcome. Nothing here authorises trading.

## Where the repositories actually stand (checked 8 Dec 2026)
- This repository (`ami-analysis-skills`, branch `main`, commit `f92c29a`) holds only the **early** analysis-skills package (10 unit tests, which pass). It does **not** contain the Stage 0.6 corrections, the Stage 2A evidence ledger or any Stage 2B material.
- Those live in the `bot-contest` repository: Stage 0.6 corrections `463d2751` / `bd11bd47` (branch `ami-analysis-skills-corrections`), Stage 2A Phase 1 `be918ca1` (branch `ami-stage2-evidence-foundation`). Neither branch is merged. How the two repositories should be reconciled is an owner decision (see the end of this file).
- The Stage 2B bootstrap calibration simulation (scripts, results, corrections) is on the separate, unmerged branch `ami-stage2b-bootstrap-calibration` of this repository (latest reported commit `675358f`, two documentation/simulation commits on top of `main`; not re-verified in this editing session). It does not change `main` or this branch.
- This documentation branch (`ami-master-plan-skills-integration`) is separate. No branch is merged and none is owner-approved.
- GLM's M15-vs-H1 work was not available in either repository. It is recorded in the research register as reported, not verified.

## Roadmap
| Stage | Name | Status | Next step | Gate |
|---|---|---|---|---|
| 1 | Research foundation (analysis skills, methodology) | COMPLETE in `bot-contest` (70 tests, 7 injected mutations caught, independently reviewed). Not present in this repo | Decide how to bring the corrected package here | Owner |
| 2A | Evidence foundation | IN PROGRESS. Phase 1 COMPLETE (ledger, feature capture, freshness, spread audit, verdict fix; 56 research tests). Phase 2 (regime study) NOT STARTED beyond design. Phase 3 (paper risk layer) NOT STARTED | Owner decides order | Owner |
| 2B | Timeframe and information validation (M15 vs H1) | **EXPLORATORY ONLY — NOT VALIDATED.** The original bootstrap p-values (0.01105 and 0.0094) are withdrawn as significance evidence because the procedure was found miscalibrated in simulation. No replacement test is approved. M15 has no operational or trading authority | Decide whether a confirmatory study is justified; any such study needs a pre-registered, simulation-calibrated statistical procedure | Owner |
| 3 | Market understanding | NOT STARTED | Per-capability hypothesis, data, tests, limits | Owner |
| 4 | Context and opportunity intelligence (scanner, events) | NOT STARTED | After 3 | Owner |
| 5 | Strategy suitability and decision intelligence | NOT STARTED | After 3 and 6 evidence | Owner |
| 6 | Scenario, risk and position analysis | NOT STARTED | Paper-only design | Owner |
| 7 | Controlled paper trading and forward observation | NOT STARTED | Needs validated stages above | Owner |
| 8 | Execution readiness assessment | NOT STARTED, BLOCKED until 7 and real cost evidence | Separate formal review | Owner |

Regime-recognition research: NOT STARTED and NOT APPROVED (no stage or name has been approved for it). M5 research: AWAITING APPROVAL and its gate is **closed**. Passing a stage never authorises the next.

## Recommended development order
1. Evidence and data quality (finish 2A; keep freshness and the ledger central).
2. Information validation (2B), done properly: written pre-registration, causal timestamps, out-of-sample only, and a statistical procedure calibrated by simulation before use (a longer sample alone does not validate a method).
3. Market-state understanding (stage 3), small set of defined descriptors, each with a hypothesis.
4. **Risk and decision gate design before scenario analysis** (a change from your preference list, which has scenario analysis first): the gate is cheap, fails closed, and gives AMI its abstention rules before anything is built that could suggest a trade. Scenario analysis follows.
5. Event and context intelligence, then opportunity scanning (both need data AMI does not hold yet: calendars and news).
6. Strategy suitability, only with out-of-sample evidence that regimes are recognisable in real time.
7. Paper trading and forward observation.
The external skills review does not override these research priorities.

## Approval gates (all need the owner)
New data collection; any new test or study (needs a question and written pre-registration); M5; changing strategies or paper-trading behaviour; any broker, credential or paid service; merging to `main`; anything that could place an order.

## Rules for every LLM working on AMI
1. Read this plan first. 2. Check the current repository and branch. 3. Check the research register. 4. Do not assume an earlier LLM's conclusions are right. 5. Separate observed results from hypotheses. 6. Separate exploratory from confirmatory findings. 7. Never invent test results or claim an unrun test passed. 8. Record any protocol change made after seeing results. 9. No new tests without a defined question and approval. 10. No new data collection without approval. 11. No M5 without explicit approval. 12. Do not change broker settings or trading configuration. 13. Do not enable live or autonomous trading. 14. Do not overwrite existing research or evidence. 15. Record changes, commits, test results and limitations. 16. If unsure, stop and ask.

## Open decisions for the owner
See the final section of [AMI_RESEARCH_REGISTER.md](AMI_RESEARCH_REGISTER.md) and the end of the changelog entry.
