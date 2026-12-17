# Auditor check of S3_DRAFT.md section 1.4 (D7). Inputs are SIMULATED test vectors, not results.
import random, math, statistics, sys, hashlib, json
def d7(d, seed=71000, B=2000):
    rng = random.Random(seed); means = []
    for _ in range(B):
        idx = [int(rng.random()*10) for _ in range(10)]
        means.append(math.fsum(d[i] for i in idx)/10)
    q = statistics.quantiles(sorted(means), n=40, method='inclusive')
    return means, q[0], q[38]
vectors = {
 "SIMULATED_ints": [3,-1,4,1,-5,9,2,-6,5,3],
 "SIMULATED_floats": [0.1,0.2,-0.3,0.4,1e-9,-2.5,3.25,0.125,-0.0625,7.0],
 "SIMULATED_allzero": [0]*10,
}
out = {"python": sys.version.split()[0]}
for k, d in vectors.items():
    means, lo, hi = d7(d)
    s = sorted(means)
    # independent cross-check: linear interpolation at p*(n-1)
    def pct(p):
        h = p*(len(s)-1); f = math.floor(h); return s[f] + (h-f)*(s[min(f+1,len(s)-1)]-s[f])
    out[k] = {"lo": repr(lo), "hi": repr(hi), "xcheck_lo": repr(pct(0.025)), "xcheck_hi": repr(pct(0.975)),
              "means_sha256": hashlib.sha256(repr(means).encode()).hexdigest()}
print(json.dumps(out, indent=1))
