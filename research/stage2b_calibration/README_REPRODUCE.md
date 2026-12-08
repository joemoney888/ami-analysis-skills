# Stage 2B bootstrap calibration: reproduction notes (simulation only, no market data)

## Reproduce from a clean directory (Python 3.12, numpy 2.5.3, scipy 1.18.1; about 4 minutes on 2 cores)
    mkdir clean && cp calib.py driver.py ztail.py clean/ && cd clean
    python3 driver.py          # runs 56 tasks (2 parallel), writes results.json
    python3 ztail.py           # prints the null tail probabilities of |Z|>=2.54 (section 8 of the report)
I did exactly this in a fresh directory: results.json matched the original run in all 56 tasks (only the timing field differs), and ztail output matched byte for byte (ztail_output.txt). All randomness is seeded, so reruns are deterministic given the same library versions.

## Map of the 56 runs (driver.py) to the report
| Group | Tasks | Settings | Used for |
|---|---|---|---|
| R1 | 12 (scenarios A-D x block 3,5,7) | n=21, circular, N=10000, B=1000, all 7 methods | calibration table (b=5), block-length sensitivity, p-value histograms (hist10), percentile-interval coverage |
| R2 | 12 (A-D x circ_notrim, mbb, stat) | n=21, b=5, N=10000, B=1000, original two methods + studentised (not for notrim) | alternative block constructions / no trimming |
| R3 | 4 | n=21, b=5, N=2000, B=5000 | more bootstrap draws |
| R4 | 12 (A-D x n=42,63,126) | b=5, N=4000, B=500, all methods | sample-size sweep |
| R5 | 16 (A,C x n=21,42,63,126 x effect 0.35, 0.5 SD) | b=5, N=4000, B=500 | power |
Seeds: A=101, B=102, C=103, D=104 for R1-R3; +10 for R4; +20 for R5. Each seed is spawned into one data stream and one bootstrap stream (np.random.SeedSequence(seed).spawn(2)), so every method and block length within a scenario sees the same simulated data.

## Where the key implementations are (calib.py)
- Data-generating processes: `gen()` (A normal; B t3/sqrt(3); C AR(1) phi=0.4, unit variance; D exp(h)*(Exp(1)-1), h AR(1) phi=0.8, innovation SD 0.5, stationary start).
- Block resampling: `boot_idx()` (circ = circular, trimmed to n; circ_notrim; mbb = non-circular; stat = stationary bootstrap).
- Original normal-approx p-value: line 63. Original centred p-value: line 64. Percentile interval and coverage: lines after 64.
- HAC standard error of the mean (Bartlett kernel, lag floor(n^(1/3))): `hac_se()`, lines 26-32.
- Studentised bootstrap: line 67 (t from the original series; t* from each resample, both HAC-studentised; two-sided proportion).
- Batch-means t: line 60 (3 consecutive batches of n/3, t with 2 d.f.).
- Ordinary t, HAC-t and autocorrelation-adjusted t: the `"t"`, `"hac_t"` and `"ar1_neff"` blocks just above line 59.

## Limits of this check
Reproducibility only shows the same code gives the same numbers. It does not show the code matches the original Stage 2B implementation, which was never available, so algorithm choices A1-A8 in the report remain my assumptions. The studentised bootstrap and batch-means method are my own specifications and are untested outside the four simulated processes.
