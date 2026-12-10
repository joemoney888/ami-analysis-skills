# AMI Trading-Rule Code-Development Skill — Specification

**Status:** DESIGN DRAFT — not implemented  
**Date:** 9 December 2026  
**Capability:** AMI Skills Catalogue K — Trading-rule code-development skill  
**Roadmap:** Supports Phase 0 foundations and the later strategy-discovery, trading-intelligence and trade-management capabilities. It does not claim those capabilities are operational.

## 1. Purpose

Define a specialist AI development skill stored in `ami-analysis-skills` that guides an authorised AI contributor through understanding, designing, implementing, testing and documenting trading-rule changes in the dedicated `AMI` application repository.

The skill serves AMI as one Artificial Money Intelligence trading management system. It must follow the canonical master plan and existing repository architecture. It must not create a competing project, parallel strategy framework or independent AMI vision.

This is a development-time skill. It is not a runtime trading strategy, strategy-selection engine, risk engine or permission to trade.

## 2. Canonical project references

Before every task, the skill must read:

1. [AMI Master Plan](https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_MASTER_PLAN.md) — mandatory first.
2. [AMI Governance](https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_GOVERNANCE.md).
3. [AMI Architecture](https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_ARCHITECTURE.md).
4. [AMI Skills Catalogue](https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_SKILLS_CATALOGUE.md).
5. [AMI Research Register](https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_RESEARCH_REGISTER.md) whenever the task touches research, data, statistical claims or evidence.
6. The relevant specifications, existing code, tests, strategy interfaces and repository instructions in the current `AMI` checkout. `bot-contest` may be inspected as a separate source repository only when the task explicitly authorises that review.

**Master-plan identity required in every report:**
- Repository: `joemoney888/ami-analysis-skills`
- Branch: `ami-master-plan-skills-integration`
- File: `docs/AMI_MASTER_PLAN.md`
- Reference: https://github.com/joemoney888/ami-analysis-skills/blob/ami-master-plan-skills-integration/docs/AMI_MASTER_PLAN.md
- Record the exact commit SHA actually read. Do not rely on a remembered SHA or assume the branch has not changed.

## 3. Repository responsibilities

| Repository | Responsibility |
|---|---|
| `ami-analysis-skills` | AMI master plan, architecture, governance, specifications, market knowledge, research/evidence protocols and AI development skills. |
| `AMI` | Dedicated AMI application implementation, application tests, runtime interfaces and implementation documentation. |
| `bot-contest` | Independent LLM demo-account trading-bot competition, its bots, workflows and contest results. It is not the AMI application repository; existing code may be source material for separately authorised review and selective adaptation. |

The skill is stored and maintained in `ami-analysis-skills`. When explicitly authorised to implement a rule, it works in the appropriate component of `AMI`. Any use of `bot-contest` as source material must be explicitly identified and authorised; the skill must not treat it as the AMI target codebase.

The skill must inspect the current target branch and repository state at task start. It must not assume that historical paths, branches, APIs, strategy interfaces or handover descriptions remain current.

## 4. Inputs required for a rule task

Before implementation, establish:

- Task identifier and explicit owner authorisation.
- Target repository, approved branch and permitted file/path scope.
- Rule name and version identifier.
- Market hypothesis: what behaviour or market condition the rule is intended to exploit and why.
- Instruments and timeframes in scope, with exact symbol mapping verified against repository configuration.
- Entry conditions, including whether signals use completed bars or permitted intrabar data.
- Exit conditions: stop, target, time exit, invalidation and any trailing/adjustment rules.
- Position-sizing interface and risk assumptions, without inventing or activating risk limits.
- Trading session, timezone, daylight-saving and market-calendar assumptions.
- Spread, commission, slippage, financing and other relevant cost assumptions.
- Required data, provenance, freshness and missing-data behaviour.
- Existing strategy interfaces, lifecycle, registry and promotion conventions.
- Required tests, evidence class and any pre-registered research protocol.

If an essential input is missing, ambiguous or contradictory, stop and ask. Do not silently fill gaps with invented parameters.

## 5. Required workflow

### Stage 0 — Authority and repository preflight

- Confirm the task-specific written authorisation.
- Read the canonical AMI master plan first and all other required references.
- Record the exact master-plan commit.
- Inspect the live `AMI` branch, commit, working tree and relevant files. Inspect `bot-contest` only if a separate source-review scope explicitly includes it.
- Identify existing strategy interfaces and the correct integration point.
- Check repository instructions, branch protections and permitted paths.
- Confirm whether the request is design-only, code implementation, testing, research or integration. These are separate permissions.

**Stop condition:** No explicit implementation authority means read-only inspection and design only. Do not write, commit, open a PR or modify a workflow.

### Stage 1 — Rule definition

Produce a concise, versioned rule specification containing:

- Hypothesis and intended market behaviour.
- Eligible instruments, timeframes and market/session conditions.
- Exact signal definitions and calculation conventions.
- Entry, exit, stop, target, invalidation and time-based rules.
- Data timing and causal availability.
- Cost and execution assumptions.
- Risk dependencies and failure behaviour.
- Known limitations and plausible failure modes.
- Required tests and proposed evidence plan.

Every condition must be objectively testable. Avoid vague instructions such as “strong momentum”, “good support” or “high probability” unless the terms are explicitly defined.

### Stage 2 — Architecture and impact assessment

- Map the rule to the existing `AMI` strategy interfaces and lifecycle; if the AMI interface does not yet exist, stop and propose its design rather than assuming the contest interface is the AMI interface.
- Identify the smallest appropriate code change.
- Identify affected registries, configuration, reports, tests and workflows.
- Check for overlap or conflict with existing rules.
- Identify shared components that must not be changed as collateral.
- State any changes requiring separate approval.

Do not create a parallel strategy registry or bypass existing strategy, risk, safety or promotion gates.

### Stage 3 — Implementation

Only after explicit task-specific code authorisation:

- Work on the approved isolated feature branch.
- Implement the smallest coherent change in the existing architecture.
- Keep the rule's parameters explicit and versioned.
- Keep signal generation separate from risk approval and execution.
- Preserve existing behaviour outside the authorised scope.
- Do not alter live strategy selections, account settings, broker connectivity, order permissions, scheduled workflows or protected branches unless separately and explicitly authorised.
- Do not include secrets, credentials or private account data in code or reports.

### Stage 4 — Tests

Create or update tests appropriate to the rule and affected interfaces. At minimum consider:

- Known-answer unit tests for every rule condition and calculation.
- Entry, exit, stop, target, invalidation and time-exit boundaries.
- Long/short symmetry where applicable.
- Missing, stale, malformed and contradictory inputs.
- Completed-bar versus incomplete-bar handling.
- Timestamp, timezone, session and daylight-saving boundaries.
- No-look-ahead and causal information availability.
- Duplicate signal and repeated invocation behaviour.
- Cost assumptions and arithmetic.
- Risk-gate interaction and rejection behaviour.
- Regression tests for existing strategies and shared interfaces.
- Deterministic reproducibility.

A test must assert an expected result; merely running code without an assertion is not adequate evidence. Report tests not run and why.

### Stage 5 — Research and evidence (separately authorised)

Code correctness does not demonstrate a trading edge.

Any backtest, candidate search, experiment, data refresh or prospective capture requires its own explicit owner approval and applicable pre-registration. Follow the AMI Research Register and evidence-integrity specification.

Keep evidence classes distinct:
- Historical reconstruction.
- Simulated/backtested results.
- Paper or shadow observations.
- Prospective observations collected after authorised activation.

Report realistic costs, sample size, uncertainty, dependence, multiple-testing exposure, holdout/forward limitations and negative or inconclusive results. Never promote a rule merely because it performed well on the data used to discover it.

### Stage 6 — Review and handover

Produce a report containing:

1. Task ID and exact authorisation relied upon.
2. AMI capability and roadmap phase served.
3. Master-plan branch and exact commit read.
4. `AMI` branch and starting/ending commit.
5. Rule name, version and specification reference.
6. Files changed and concise explanation.
7. Tests actually run, exact commands and results.
8. Tests not run and reasons.
9. Research/evidence performed, evidence class and limitations — or explicitly state none was authorised/performed.
10. Known defects, risks, dependencies and rollback approach.
11. Whether the change is ready for independent review.
12. Separate decisions still required for research, promotion, integration or execution.

Do not claim a rule is profitable, validated, approved, active or deployed unless the corresponding evidence and owner decision exist.

## 6. Explicit authority gates

| Activity | Skill may do it only when |
|---|---|
| Read repositories and documents | Within ordinary repository access and task scope. |
| Draft a rule specification | The task requests design or planning. |
| Write code in `AMI` | The owner has explicitly authorised implementation, repository, branch and scope. |
| Run existing/local tests | The task authorises the relevant test activity and it does not trigger prohibited data collection or external actions. |
| Run backtests, experiments or candidate searches | Separate explicit research approval and required pre-registration exist. |
| Refresh or collect data / use providers | Separate explicit data/provider approval exists. |
| Commit or open a pull request | Explicit permission covers the action and target branch/repository. |
| Merge, promote or activate a rule | Separate explicit owner approval for that exact step. |
| Connect to a broker or place/modify/cancel orders | Separate formal execution authority exists; this specification grants none. |

Approval for one row does not imply approval for another.

## 7. Mandatory prohibitions

The skill must never:

- Write to `AMI` without explicit task-specific implementation authorisation.
- Modify `bot-contest` unless a separate task explicitly authorises that repository and scope.
- Assume this skill specification itself grants write permission.
- Modify `main`, protected branches, branch protections or `path-guard.yml` without separate approval.
- Change active strategies, promotion state, account allocations, risk limits or trading configuration without separate approval.
- Start research, backtests, candidate searches, provider calls, data refreshes or prospective capture without separate approval.
- Add broker access or execution capability.
- Force a trade, weaken a safety gate or bypass a failed/unknown risk check.
- Overwrite, truncate, relabel or silently rewrite historical evidence.
- Conceal failed tests, negative results, uncertainty or missing data.
- Claim an untested, unreviewed or unapproved rule is ready for trading.

## 8. Failure and escalation behaviour

Stop and report when:

- The master plan or required specification cannot be read.
- The checked-out branch/commit differs from the authorised target.
- The working tree contains unexpected changes.
- The existing architecture does not provide a safe integration point.
- Rule requirements are ambiguous or internally inconsistent.
- Required data or symbol mapping is missing or unverified.
- A change would exceed the approved file/path scope.
- Tests reveal regressions or safety-gate bypasses.
- A request would require unapproved research, data collection, promotion or execution.

State what is blocked, the evidence for the block, and the smallest owner decision needed to proceed.

## 9. Acceptance criteria for the skill itself

The eventual skill implementation is not complete until independent reviewers can verify that:

1. It always reads and identifies the canonical master plan before work.
2. It inspects live repository state rather than relying on stale handovers.
3. It distinguishes design, implementation, testing, research, integration, promotion and execution permissions.
4. It refuses code writes when task-specific implementation authorisation is absent.
5. It targets the approved `AMI` architecture and interfaces, reuses suitable existing AMI foundations and does not create a competing framework.
6. It requires objectively defined, versioned trading rules.
7. It generates meaningful tests including causal/no-look-ahead and failure cases.
8. It does not treat code correctness or backtest performance as strategy approval.
9. It preserves existing evidence and safety controls.
10. It produces a complete, truthful, reproducible handover report.
11. It has documented negative tests proving prohibited actions are not taken.
12. Its own tests and documentation are reviewed before the skill is treated as operational.

## 10. Current repository observations — initial design only

The inspected `ami-analysis-skills` branch contains a read-only Python analysis package under `research/analysis_skills/` and project documentation under `docs/`. The dedicated `AMI` repository has an initial Python structural scaffold on branch `ami-foundation`; it does not yet contain operational trading functionality.

The inspected `bot-contest` main and `safety/freshness-and-stop-gates` trees contain existing strategy code under `bots/`, strategy/research code under `research/`, rule ideas under `research/ideas/`, rule-related code under `research/upcomers/`, tests, registries and promotion-related components. These observations identify likely integration areas only; they do not establish which path is correct for every new rule. The skill must inspect the current target branch and determine the correct location for each task.

No implementation, code change, test run, backtest, data collection, integration, promotion, broker action or trading action is authorised or performed by this design document.

## 11. Open design questions for independent review

Reviewers should determine whether the specification adequately defines:

- The skill's actual packaging/discovery format in `ami-analysis-skills` (the current repository has a Python analysis package, not yet a general skill directory convention).
- The task-authorisation mechanism and how it is represented in a handover.
- The preferred rule-specification template and versioning convention.
- The correct future `AMI` interfaces for different rule families; do not assume one implementation path fits all. Existing `bot-contest` interfaces are reference material only and must be assessed for suitability before any authorised adaptation.
- The separation between rule code, candidate research, registry entry, promotion and live strategy selection.
- The minimum safe test suite and the tests that require separate research approval.
- How to prevent accidental writes or execution if the skill is used by an AI with broad repository/tool permissions.

Reviewers must read the same canonical AMI master plan first, state its exact commit, and report conflicts rather than proposing a competing AMI direction.

**Review request:** Assess completeness, clarity, implementability, repository fit and safety. Identify material defects and acceptance tests. Do not implement the skill, modify any repository, run experiments or change trading configuration as part of this review.
