# AMI research register

Verified = I (Claude) ran it or read the artifact in this session. Reported = stated in a handover; artifact not seen. All Stage 2B findings are **exploratory**.

## Stage 1: analysis skills (COMPLETE in `bot-contest`; not in this repository)
Commits `463d2751`, `bd11bd47` (branch `ami-analysis-skills-corrections`, unmerged). Verified at the time: 70 unit tests pass, 7 injected mutations detected. Stage 1 snapshot of 7 Dec 2026 is descriptive, not evidence of edge. Independent reviewer's limits: returns can span market closures, Fisher intervals may be too narrow, reliability ignores volatility clustering, short window, ATR percentile not time-of-day adjusted, duplicated warnings.

## Stage 2A: evidence foundation
Phase 1 COMPLETE: commit `be918ca1` on `ami-stage2-evidence-foundation` (unmerged). Verified: 56 research tests and 70 analysis-skills tests pass; schedules, workflows and collection untouched. Added: hash-chained append-only ledger (refuses duplicates, future-dated records, backwards clock, `data_end` exits), causal feature capture, freshness gate, spread audit, and a corrected doctor verdict (the old "TRADE-WORTHY CANDIDATE EXISTS" wording is gone).
Limitations: no historical spread series (one bid/ask snapshot, 1 Dec 2026 10:13 UTC); bars are bid-only; costs are a snapshot x 1.5 assumption; a latent bug means `symbols.json` probably never refreshes in CI (unfixed, workflow changes not allowed); the ledger only records forward trades from the next loop run onward.
Phase 2 (regime recognisability study, working name "Stage 2R" to avoid clashing with GLM's Stage 2B): NOT STARTED. A design and pre-registered descriptors were drafted in conversation only; no pre-registration was committed and no analysis was run. It was paused when the owner redirected work to this master plan. Phase 3 (paper-only risk layer): NOT STARTED.

## Stage 2B: M15 vs H1 (GLM; EXPLORATORY; reported, not verified by Claude)
Question: does M15 add information inside an H1 period? Seven instruments (EURUSD, GBPUSD, GBPJPY, XAUUSD, WTI, NAS100, SPX500), 12 weeks (8 Sep to 1 Dec 2026), 39,218 M15 bars (an earlier 39,224 was a transcription error); H1 was resampled from M15, not native.
Reported findings: M15 improved out-of-sample volatility forecasts (pooled daily mean QLIKE gain 0.113, 95% interval 0.040 to 0.209 by a 5-day circular block bootstrap on 21 days); mostly from RV30 and RV15, the M15 ATR ratio adds little; after correcting a 15-minute timestamp asymmetry M15 detects some volatility changes first (62 to 85% of episodes, 15 to 45 min median lead). Five-of-five cluster sign test: exact one-sided p 0.031, two-sided 0.0625 (an earlier 0.125 was withdrawn). Per instrument, gains are positive in mean but only about 50 to 60% of days; only SPX500 survives Holm correction.
Not supported: directional gain, reversal or breakout advantage, any downstream decision improvement. Index-direction deterioration is suggestive only.
Governance: the actual pre-registration and Stage 2A modules were unavailable to GLM; protocol v0.9 was a substitute, not an approved pre-registration. Reproducibility, internal validity, pre-registration compliance and confirmatory evidence are four different things and only the first is partly established.
Statistical points still open (not examined by me in this session): the p-value uses a normal approximation from the bootstrap standard deviation, with a separate centred-bootstrap p of 0.0094; only 21 daily observations; block length and circular assumptions; the first OOS week drives nominal significance in one leave-one-week-out case. Method of null construction needs independent review before the inference is treated as closed.
M5: not authorised, gate closed. Outstanding prerequisites include the pre-registration, native H1 data, longer history, historical spreads and commission evidence (for any cost or net-performance claim), and a defined confirmatory question.

## Requirements for any future pre-registration
Bar-close timestamps for every timeframe; explicit decision time; strictly causal alignment; out-of-sample evaluation of detector families; named test families and multiplicity method; dependence structure for cross-instrument inference; fixed bootstrap method, block length and null; defined event matching and false-alarm method; explicit success and failure criteria; a defined downstream decision endpoint if decision improvement is claimed.

## Outstanding questions for the project owner
1. Repository: bring the corrected analysis package (`bd11bd47`) and the Stage 2A work here, or keep them in `bot-contest`? This repository does not contain them.
2. Resume the regime study ("Stage 2R") next, or do the read-only review of the GLM reconciliation first? Both were requested; only one can come first.
3. Supply the GLM Stage 2B files (code, pre-registration or protocol v0.9, data archive) so the reconciliation can be checked rather than taken as reported.
4. Name or link the external trading-skills project, if you want a licence recorded.
5. Owner name: documents use "project owner"; handovers name it differently (Joe, Giuseppe Costanza).
6. Authorise or refuse collection of timestamped bid/ask quotes (needed before any cost claim).
