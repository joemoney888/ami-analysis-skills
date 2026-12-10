# AMI changelog

## 2026-12-10 — Dedicated AMI implementation repository established

Documentation and repository-foundation update following the owner's approval.

- Established the three-repository split: `ami-analysis-skills` owns plans/specifications/governance/AI skills; `AMI` owns the AMI application implementation; `bot-contest` remains the separate demo-account LLM competition.
- Updated the canonical master plan, architecture, governance, skills catalogue, trading-rule development skill and sequenced implementation plan to make `joemoney888/AMI` the implementation target.
- Created the initial AMI scaffold on branch `ami-foundation`, based on initial `main` commit `707c027ff4b270081bc1cfc0bc7472829d1fd2b4`; scaffold head at this update: `79254f1fcdc7257ede5a740c1fbe493505d1b642`.
- The AMI scaffold contains project documentation, minimal Python packaging metadata, an empty package namespace and a test placeholder. It contains no trading functionality and no code migrated from `bot-contest`.
- Existing contest and Stage 2A work is classified as source material for read-only assessment and selective adaptation only. No contest code, configuration or workflows were changed.
- No tests, backtests, experiments, provider calls, data collection, broker actions or trading actions were performed. No merge to `main`, strategy approval or execution authority was granted.

## 2026-12-09 — AMI vision and roadmap correction
Documentation-only update on branch `ami-master-plan-skills-integration`.

- Corrected the expansion of AMI to **Artificial Money Intelligence** and defined its purpose as an intended automated trading management system; research and evidence work are supporting capabilities, not the product identity.
- Reworked the master plan around the end-to-end trading system: foundations, market intelligence, scanners, news/event intelligence, strategy discovery/adaptation, trading intelligence, trade management, risk/account protection, learning, validation and execution readiness.
- Recorded the owner's daily opportunity-search ambition: AMI should actively search for suitable participation every trading day; failure of one strategy is not an excuse to stop looking. No trade is forced and genuine safety blocks remain binding; unexplained no-trade days require diagnosis.
- Added strategy discovery and adaptation as a core capability, not merely a deferred research item.
- Made market scanners and news/event intelligence explicit roadmap capabilities.
- Reserved formal AMI philosophy for a later phase, after the other core capabilities have been built.
- Updated architecture, skills catalogue and governance so LLMs have a common reference and consistent reporting requirements.
- No code, tests, workflows, market data, trading configuration, broker settings or research results were changed. No experiments or data collection were run. No branch was merged and no trading authority was granted.
