"""Simulation-only calibration study of the Stage 2B date-clustered block-bootstrap procedure. No market data. Writes only to /tmp/ami_calib.
Algorithm (ASSUMPTIONS A1-A8 are my reading of the handover text; the original code was not available):
 A1 x = n daily values (n=21). A2 circular blocks of length b: block = x[(s+k) mod n], k=0..b-1.
 A3 starts s ~ iid Uniform{0..n-1}. A4 nb=ceil(n/b) blocks sampled independently with replacement, concatenated (25 values for b=5) and TRIMMED to the first n.
 A5 NO re-centring of x before resampling; draws m*_i = mean of the trimmed resample, i=1..B.
 A6 normal-approx p = 2*(1-Phi(|xbar|/sd(m*))), sd with ddof=1.   A7 centred-bootstrap p = #{|m*_i - xbar| >= |xbar|}/B (two-sided, no +1 correction).
 A8 percentile interval = (2.5%, 97.5%) of m*; "coverage" = interval contains the true mean 0.
Studentised bootstrap (my specification): t=xbar/se_HAC(x); t*_i=(m*_i-xbar)/se_HAC(resample_i); p=#{|t*_i|>=|t|}/B. se_HAC = Bartlett-kernel lag floor(n^(1/3)) variance of the mean."""
import numpy as np, json, sys, time
from scipy import stats

def gen(scn, rng, N, n, d=0.0):
    if scn == "A":   x = rng.standard_normal((N, n)); sd = 1.0
    elif scn == "B": x = rng.standard_t(3, (N, n)) / np.sqrt(3.0); sd = 1.0
    elif scn == "C":
        phi = 0.4; e = rng.standard_normal((N, n)); x = np.empty((N, n)); x[:, 0] = e[:, 0]
        for t in range(1, n): x[:, t] = phi * x[:, t-1] + np.sqrt(1 - phi**2) * e[:, t]
        sd = 1.0
    elif scn == "D":
        phi, s = 0.8, 0.5; h = np.empty((N, n)); h[:, 0] = rng.standard_normal(N) * s / np.sqrt(1 - phi**2)
        eta = rng.standard_normal((N, n))
        for t in range(1, n): h[:, t] = phi * h[:, t-1] + s * eta[:, t]
        x = np.exp(h) * (rng.standard_exponential((N, n)) - 1.0); sd = np.exp(s**2/(1-phi**2))**0.5   # sd = sqrt(E[exp(2h)]*1)
    return x + d * sd

def hac_se(R, lag):
    """R (..., n). Bartlett HAC standard error of the mean."""
    n = R.shape[-1]; Rc = R - R.mean(-1, keepdims=True)
    v = (Rc * Rc).sum(-1) / n
    for k in range(1, lag + 1):
        v = v + 2 * (1 - k / (lag + 1)) * (Rc[..., :-k] * Rc[..., k:]).sum(-1) / n
    return np.sqrt(np.maximum(v, 1e-300) / n)

def boot_idx(rng, Nc, B, n, b, kind):
    if kind in ("circ", "circ_notrim"):
        nb = -(-n // b); s = rng.integers(0, n, (Nc, B, nb)); idx = ((s[..., None] + np.arange(b)) % n).reshape(Nc, B, nb * b)
    elif kind == "mbb":
        nb = -(-n // b); s = rng.integers(0, n - b + 1, (Nc, B, nb)); idx = (s[..., None] + np.arange(b)).reshape(Nc, B, nb * b)
    elif kind == "stat":
        idx = np.empty((Nc, B, n), dtype=np.int64); idx[..., 0] = rng.integers(0, n, (Nc, B))
        jump = rng.random((Nc, B, n)) < 1.0 / b; new = rng.integers(0, n, (Nc, B, n))
        for t in range(1, n): idx[..., t] = np.where(jump[..., t], new[..., t], (idx[..., t-1] + 1) % n)
    return idx if kind == "circ_notrim" else idx[..., :n]

def wilson(k, N, z=1.96):
    p = k / N; c = (p + z*z/(2*N)) / (1 + z*z/N); h = z * np.sqrt(p*(1-p)/N + z*z/(4*N*N)) / (1 + z*z/N); return [float(c-h), float(c+h)]

def run(scn, n, b, kind, N, B, seed, methods, d=0.0, chunk=200, lag=None):
    ss = np.random.SeedSequence(seed); rg, rb = [np.random.default_rng(s) for s in ss.spawn(2)]
    lag = lag or int(np.floor(n ** (1/3))); P = {m: [] for m in methods}; cov = []
    for c0 in range(0, N, chunk):
        Nc = min(chunk, N - c0); x = gen(scn, rg, Nc, n, d); m = x.mean(1); s = x.std(1, ddof=1)
        if "t" in methods: P["t"].append(2 * stats.t.sf(np.abs(m) / (s / np.sqrt(n)), n - 1))
        he = hac_se(x, lag)
        if "hac_t" in methods: P["hac_t"].append(2 * stats.t.sf(np.abs(m) / he, n - 1))
        if "ar1_neff" in methods:
            xc = x - m[:, None]; r1 = (xc[:, :-1] * xc[:, 1:]).sum(1) / (xc * xc).sum(1)
            ne = np.clip(n * (1 - r1) / (1 + r1), 2.0, n); P["ar1_neff"].append(2 * stats.t.sf(np.abs(m) / (s / np.sqrt(ne)), ne - 1))
        if "batch3" in methods:
            bm = x.reshape(Nc, 3, n // 3).mean(2); P["batch3"].append(2 * stats.t.sf(np.abs(m) / (bm.std(1, ddof=1) / np.sqrt(3)), 2))
        if any(k in methods for k in ("orig_normal", "orig_centred", "stud_boot")):
            idx = boot_idx(rb, Nc, B, n, b, kind); R = x[np.arange(Nc)[:, None, None], idx]; ms = R.mean(2)
            if "orig_normal" in methods: P["orig_normal"].append(2 * stats.norm.sf(np.abs(m) / ms.std(1, ddof=1)))
            if "orig_centred" in methods: P["orig_centred"].append((np.abs(ms - m[:, None]) >= np.abs(m)[:, None]).mean(1))
            lo, hi = np.percentile(ms, [2.5, 97.5], axis=1); cov.append((lo <= 0) & (0 <= hi))
            if "stud_boot" in methods and kind != "circ_notrim":
                ts = (ms - m[:, None]) / hac_se(R, lag); P["stud_boot"].append((np.abs(ts) >= np.abs(m / he)[:, None]).mean(1))
    out = {"scn": scn, "n": n, "b": b, "kind": kind, "N": N, "B": B, "seed": seed, "d": d, "lag": lag, "methods": {}}
    for k, v in P.items():
        if not v: continue
        p = np.concatenate(v); r = {}
        for a in (0.01, 0.05, 0.10):
            q = int((p < a).sum()); r["rej_%g" % a] = [q / N] + wilson(q, N)
        r["hist10"] = (np.histogram(p, bins=10, range=(0, 1))[0] / N).round(4).tolist(); out["methods"][k] = r
    if cov:
        cv = np.concatenate(cov); q = int(cv.sum()); out["pct_ci_cover95"] = [q / N] + wilson(q, N)
    return out

if __name__ == "__main__":
    task = json.loads(sys.argv[1]); t0 = time.time(); r = run(**task); r["secs"] = round(time.time() - t0, 1)
    print(json.dumps(r))
