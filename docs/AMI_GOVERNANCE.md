# AMI governance

**AMI = Artificial Money Intelligence**, an intended automated trading management system. The master plan is the single source of truth for its purpose and roadmap. Anything not listed as allowed below needs the project owner's written approval. Approval for one step is not approval for the next.

## Required reading and working order for every LLM/contributor

Before reporting, planning, reviewing, coding or testing:
1. Read `docs/AMI_MASTER_PLAN.md` first.
2. Read this file.
3. Read the relevant sections of `docs/AMI_ARCHITECTURE.md` and `docs/AMI_SKILLS_CATALOGUE.md`.
4. For research, data, statistical claims or evidence work, read `docs/AMI_RESEARCH_REGISTER.md`.
5. Inspect the live repository, branch, commit and relevant files. Historical handovers are not proof of current state.
6. Confirm the task is within the owner's explicit approval. If not, stop at read-only review/design and ask.

Every handover/report must state the AMI capability and roadmap phase it serves; repository, branch and commit; files changed; read-only versus write activity; commands/tests actually run and results; evidence class and limitations where relevant; outstanding defects and dependencies; and any owner decision required. Never say a design is implemented, a test passed if it was not run, or a capability is validated/operational without supporting evidence.

## Permission table

| Area | Allowed without asking | Needs owner approval |
|---|---|---|
| Reading | Inspect repositories, existing data and documents | Reading any account, broker or credential |
| Documentation | Propose edits; make documentation-only changes on a separate branch when requested/within the assigned task | Changing recorded research results/protocols; changing protected/default branches; merging |
| Code | Read-only review; isolated AMI application work only when specifically authorised | Any implementation not specifically authorised; merging; changing AMI strategies, paper-trading behaviour, collection schedules or workflows |
| Data | Use data already in the repositories for an authorised task | Any new collection, refresh, provider, subscription or paid service |
| Research | Describe, review and design | Running any new study, experiment, backtest campaign or candidate search unless explicitly authorised and pre-registered; M5 (closed); confirmatory tests |
| Risk limits | Describe and design mechanisms | Setting or activating any risk limit, allocation or sizing policy |
| Trading | Nothing that can reach a broker | Broker access; anything that could place, modify or cancel an order; live or autonomous trading |

Do not change `main`, repository protections or `path-guard.yml` without explicit owner approval. AMI application implementation belongs in `joemoney888/AMI`. Do not modify `bot-contest` or `index` unless the owner explicitly authorises that exact repository and task. `bot-contest` remains the separate demo-account competition; its workflows and contest operation must not be changed as collateral AMI work. The `ami-analysis-skills` repository remains the authority for plans, specifications, governance, research knowledge and AI development skills.

## Daily opportunity-search ambition

AMI is intended to search its approved markets actively every trading day and seek suitable participation. Failure of one strategy to find a setup is not proof that the market has no opportunity; strategy coverage and scanning must be investigated. A no-trade day must be explained with the markets/strategies searched and the specific reason no trade qualified. Distinguish a strategy/coverage gap from a genuine data, account, operational or risk block. Never force a trade or bypass a safety block to meet a daily target.

## Research and evidence rules

Pre-register before an authorised test: question, calculations, thresholds, timestamps, nulls, success/failure criteria, test families, multiplicity handling and dependence structure. Frozen thresholds only: no whole-history percentiles, no hindsight, no defining regimes by where strategies made money. Changes after seeing results are recorded as changes. Exploratory findings stay labelled exploratory. A negative or inconclusive result is valid. Historical reconstruction, simulated backtest, paper-shadow and prospective observation are distinct evidence classes.

Stale, unknown or unavailable data is never silently used. Timestamps follow a documented causal convention. Cost assumptions are labelled as assumptions. Trial counts and multiple-testing exposure are not edited by hand. Preserve source data and prior evidence; never silently overwrite or rewrite historical records.

Before a statistical procedure is used to make an inferential claim in AMI it must have: a written specification; a defined null hypothesis and test statistic; a pre-specified sampling and resampling procedure; simulation-based calibration under plausible data-generating processes; reported Monte Carlo uncertainty; a documented sample-size and power assessment; and a clear separation of exploratory from confirmatory results. Calibration under simulated processes is necessary but does not prove validity on real market data. No method gains approval merely because it performs better than a previously rejected method, and a longer sample does not by itself validate one. Approval of any statistical method is the owner's decision.

## Strategy and execution controls

A discovered strategy is a candidate, not an active strategy. Discovery, evaluation, approval, selection and execution are separate stages. No LLM or component may silently change active trading rules or promote a candidate to trading authority. All strategy versions, tests, approvals and retirement decisions must be traceable.

Research and recommendation, risk approval, explicit owner authorisation and execution are separate. A scanner alert is not an order. A risk PASS is not authorisation. No broker access or order capability is authorised unless the owner makes a separate explicit decision.
