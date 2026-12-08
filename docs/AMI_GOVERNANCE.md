# AMI governance

Anything not listed as allowed needs the project owner's written approval. Approval for one step is not approval for the next.

| Area | Allowed without asking | Needs owner approval |
|---|---|---|
| Reading | Inspect repositories, existing data and documents | Reading any account, broker or credential |
| Documentation | Create or correct docs on a branch | Changing a recorded research result or protocol |
| Code | Work on a separate branch; tests; paper-only, isolated code | Merging to `main`; changing existing strategies, paper-trading behaviour, collection schedules or workflows |
| Data | Use data already in the repositories | Any new collection, refresh, provider, subscription or paid service |
| Research | Describe and design | Running any new study (needs a question and a committed pre-registration first); M5 (closed); confirmatory tests |
| Risk limits | Build mechanisms that are unset and fail closed | Setting or activating any risk limit, allocation or sizing policy |
| Trading | Nothing | Anything that could place an order; broker access; live or autonomous trading |

## Research rules
Pre-register before testing: question, calculations, thresholds, timestamps, nulls, success and failure criteria, test families, multiplicity handling and dependence structure. Frozen thresholds only: no whole-history percentiles, no hindsight, no defining regimes by where strategies made money. Changes after seeing results are recorded as changes. Exploratory findings stay labelled exploratory. A negative or inconclusive result is a valid result. Ami remains separate from BF, BFG and the contest systems.

## Evidence rules
Stale, unknown or unavailable data is never silently used. Timestamps follow one bar-close convention. Cost assumptions are labelled as assumptions. The multiple-testing count (including the separate index-repo ledger) is not edited by hand.

## Statistical procedures
Before a statistical procedure is used to make an inferential claim in AMI it must have: a written specification; a defined null hypothesis and test statistic; a pre-specified sampling and resampling procedure; simulation-based calibration under plausible data-generating processes; reported Monte Carlo uncertainty; a documented sample-size and power assessment; and a clear separation of exploratory from confirmatory results. Calibration under simulated processes is necessary but does not prove validity on real market data. No method gains approval merely because it performs better than a previously rejected method, and a longer sample does not by itself validate one. Approval of any statistical method is the owner's decision.
