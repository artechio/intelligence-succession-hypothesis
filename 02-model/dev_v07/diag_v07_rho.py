"""v0.7 development check (seed 5 and 11, development only): realised window-level
correlation of true dZ and dlnK, and median H1 estimate, in the compute-error rows.
Run from the repository root."""
import sys; sys.path.insert(0,"02-model"); sys.stdout.reconfigure(encoding="utf-8")
import numpy as np, power_simulation as ps
cache={}
for scen in ["main","compute error 2×","compute error 2× + adoption–compute correlation 0.5","compute error 3× + adoption–compute correlation 0.8",
             "compute error 2× + yearly adoption–compute correlation 0.5","compute error 3× + yearly adoption–compute correlation 0.8"]:
    if scen not in ps.SC: print("missing",scen); continue
    sc=ps.SC[scen]; lam=ps.lock_lambda("H1",scen,cache)
    rng=np.random.default_rng(5)
    sim=ps.simulate(rng,20000,lam,sc,groups=1000)
    z=-np.log(1-sim["s"]) if "s" in sim else None
    keys=[k for k in sim if hasattr(sim[k],"shape")]
    if scen=="main": print(keys)
    t=sim["t"]; idx=[int(np.argmin(abs(t-b))) for b in range(ps.YEARS+1)]
    dz=np.diff(sim["z"][:,idx],axis=1); dk=np.diff(sim["ln_k"][:,idx],axis=1)
    if scen=="main": print("shapes",sim["t"].shape,sim["z"].shape,sim["ln_k"].shape)
    dzw=dz-dz.mean(1,keepdims=True); dkw=dk-dk.mean(1,keepdims=True)
    print(scen, "lam %.3f"%lam, "corr(dZ,dlnK) %.3f, within developers %.3f"%(np.corrcoef(dz.ravel(),dk.ravel())[0,1],np.corrcoef(dzw.ravel(),dkw.ravel())[0,1]))
    r=ps.run(20,lam,"very precise",1500,sc,seed=11,tests=("H1",))
    print("   median beta-hat %.3f  false sup %.2f%%"%(r["est_h1"],100*r["h1"]["supported"]/r["reps"]))
