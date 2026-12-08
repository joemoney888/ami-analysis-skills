# Corrections and qualifications to the Stage 2B bootstrap calibration report

Added after external review (9 Dec 2026 session, 8 Dec 2026 UTC). The simulation code (`calib.py`, `driver.py`, `ztail.py`) and `results.json` are unchanged; this file only records what the original report should have said. Simulation only; no market data.

## 1. The 126-observation studentised-bootstrap result is borderline, not a clean pass
Null rejection at the 5% level, n = 126, b = 5, N = 4,000 datasets, B = 500 draws (estimate [95% Wilson interval]), from `results.json`:

| Scenario | Rate |
|---|---|
| A normal | 5.25% [4.60, 5.99] |
| B heavy-tailed | 4.25% [3.67, 4.92] |
| C AR(0.4) | 5.98% [5.28, 6.75] |
| D clustered, skewed | 3.95% [3.39, 4.60] |

The AR(0.4) interval reaches 6.75%, above the 6.5% bound I used for "acceptable", so the original statement that the method is "approximately calibrated at n = 126" is withdrawn in that form. Correct wording: the method looked promising at n = 126 on four assumed processes, with the AR(0.4) result borderline. It is not shown to be calibrated on the real QLIKE series, and no intermediate sample sizes (between 63 and 126) were tested, so 126 is not an established minimum.

## 2. Batch-means t is a candidate, not an approved method
It was calibrated at n = 21 on the four simulated processes (rejection 4.3% to 5.6% at the 5% level). That relies on three 7-day batches being roughly independent and representative, with only 2 degrees of freedom and low power. Four assumed processes cannot establish this for the actual AMI series. No method is approved as AMI's statistical test.

## 3. Scenario D standard-deviation scaling error (documented, not fixed in the code)
`gen()` in `calib.py` returns `sd = sqrt(exp(s^2/(1-phi^2))) = 1.414` for scenario D. The true marginal SD is `sqrt(exp(2 s^2/(1-phi^2))) = 2.003` (checked: empirical 1.991 on 400,000 simulated series). The in-code comment is wrong. Effect: none on any reported result, because `sd` only scales a non-zero effect `d`, and every scenario D run used `d = 0` (the power runs R5 cover scenarios A and C only). It must be fixed before the script is reused for power studies on scenario D.

## 4. Status of every method
None of the alternative methods has been validated against the real QLIKE data-generating process. All calibration evidence is from four assumed processes and my own specifications of the studentised bootstrap and batch-means methods. Algorithm details A1 to A8 for the original procedure remain my assumptions, because the original code was not available.

## 5. Position recorded
The original bootstrap procedure is rejected as a significance method. The two reported p-values (0.01105 and 0.0094) are uncalibrated and withdrawn as evidence of significance; they stay in the historical record as exploratory outputs. Stage 2B stays EXPLORATORY ONLY and NOT VALIDATED. No replacement test has been chosen. M5 remains closed and M15 has no operational or trading authority.
