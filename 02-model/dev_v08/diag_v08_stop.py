"""v0.8 development diagnostic (POST HOC; GPT-6.2 re-review of v0.7, finding 6).
Operating characteristics of the lock-grid pass rule under the v0.7 stopping
rule: chunks of 5,000 runs until the conditional denominator (runs reaching an
analysis) is at least 25,000, at most 400,000 runs. Each run reaches an
analysis with probability pi; given that, it is an error with probability q.
The rate over all runs has true value p = pi * q. Pass: count <= 99.9 %
quantile of Binomial(n, 0.025), at whatever n is reached (v0.8 rule: no cap
exemption): with a true rate of 2.5 % the chance of a
false failure; with 3.0 % the power. 1,000,000 simulated rows per setting; seed 20300301."""
import numpy as np
from scipy import stats

CHUNK, MIN_D, CAP, SIMS = 5000, 25000, 400000, 1_000_000
rng = np.random.default_rng(20300301)
c = lambda n: stats.binom.ppf(0.999, n, 0.025)
print("Each rate is checked at a true value of 2.5 % (chance of a false failure) and 3.0 % (power).")
print("pi | mean runs | runs, 1st-99th percentile | P(fail), all-run rate at 2.5% | at 3.0% | P(fail), conditional rate at 2.5% | at 3.0% | conditional n, 1st percentile")
kmax = CAP // CHUNK
for pi in [1.0, 0.75, 0.5, 0.25, 0.1, 0.07, 0.03, 0.01]:
    D = np.zeros(SIMS, dtype=np.int64); N = np.zeros(SIMS, dtype=np.int64)
    done = np.zeros(SIMS, dtype=bool)
    for k in range(kmax):
        act = ~done
        D[act] += rng.binomial(CHUNK, pi, act.sum()); N[act] += CHUNK
        done |= (D >= MIN_D) | (N >= CAP)
        if done.all():
            break
    cN, cD = c(N), c(np.maximum(D, 1))
    out = []
    for p in (0.025, 0.030):                     # all-run rate: errors can occur only among the D
        q = p / pi                               # runs that reach an analysis, at rate p / pi
        out.append(np.mean(rng.binomial(D, q) > cN) if q <= 1 else float("nan"))
    for q in (0.025, 0.030):                     # conditional rate: errors among runs reaching an analysis
        out.append(np.mean(rng.binomial(D, q) > cD))
    print("%.2f | %d | %d-%d | %.5f | %.5f | %.5f | %.5f | %d" % (pi, N.mean(), np.percentile(N, 1), np.percentile(N, 99),
          out[0], out[1], out[2], out[3], np.percentile(D, 1)))
