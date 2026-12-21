"""v0.8 crash check of the critic's held-out rows (mapping rule 4 of
02-model/HELDOUT_BRIEF_v0.8.md): each row is run for 300 replications with
development seed 20300801 + i, and only whether it completes, its lambda and the
number of replications are printed. No outcome or error count is computed or
printed. Run from the repository root."""
import sys; sys.path.insert(0, "02-model"); sys.stdout.reconfigure(encoding="utf-8")
import power_simulation as ps
cache = {}
for i, (row, test, scen, noise, devs) in enumerate([r for r in ps.LOCK_ROWS if r[0].startswith("HO-")]):
    lam = ps.lock_lambda(test, scen, cache)
    r = ps.run(devs, lam, noise, 300, ps.SC[scen], seed=20300801 + i, tests=(test,))
    print("%s %s ran: lambda %.3f, replications %d" % (row, test, lam, r["reps"]), flush=True)
