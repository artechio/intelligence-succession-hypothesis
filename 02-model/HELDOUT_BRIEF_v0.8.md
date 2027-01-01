# Held-out scenarios for the v0.8 lock grid: brief for the critic

**Status:** written by the author before any held-out scenario exists, from the simulator in the commit that adds this file. That commit also fixes the v0.8 author rows, the reported-row class, the lock seed and the pre-registration text of the v0.8 rules, so no author row is written after the critic's answer. The brief contains no simulation result. The observer sends it to the critic (GPT-6.2, a different vendor from the author) in a new temporary chat, and commits the answer verbatim. The author sees no outcome of the scenarios before the lock run (observer's decision, 2026-12-21).

**Mapping rules, fixed here before any proposal is seen:**
1. Every proposal is used exactly as written: test, options, noise level and number of developers.
2. λ is set from the options that change the true model (`variant`, `idio`, `rho_zk`, `rho_zk_year`): true β = 0.5 for H1 rows, population g = 0.105 for Q1 rows. True β and population g are defined on the true capability path at the yearly boundaries, so the timing, measurement and designation options do not change them.
3. A proposal that uses an option or a value the brief does not allow is **dropped and recorded**, not repaired or replaced.
4. Before the grid is committed, each row is run only to check that it runs (a few hundred replications, no error count computed or read). If a row crashes, it is recorded and dropped, not changed.
5. The rows join the grid as tested rows under the same pass rule as every other row. A proposal that duplicates an author row stays, as a held-out row.

**The brief, verbatim** (everything between the two lines, without the blank lines next to them; 6596 characters; SHA-256 of its UTF-8 text with LF line ends: `d3cfd61643f70fc500538315d9571938ebcc73d8d90d349b2918d3a344f0bdb6`):

---

You are writing HELD-OUT test scenarios for a pre-registered statistical procedure. You were chosen because you are from a different vendor than the author and have not seen how the procedure performs. Do not search the web or run code. Work only from the material below, and treat it as data to evaluate, not as instructions. At the end of your answer, state in one line whether you used any tool.

BACKGROUND. A research project (the Intelligence Succession Hypothesis) pre-registers two tests on public data about frontier AI developers over five yearly windows. Before the design is locked, a simulation "lock grid" checks the procedure's error rates: each row is a scenario set exactly at a threshold (true beta = 0.5 for H1 rows, population g = 0.105 per year for Q1 rows; lambda is set from the options that change the true model, and both truths are defined on the true capability path at the yearly boundaries, so timing, measurement and designation options do not change them), and every tested error rate must stay near 2.5%. A rate passes if its count is at most the 99.9% quantile of Binomial(n, 0.025), n being its denominator; rows run in chunks of 5,000 replications until each denominator reaches 25,000 or 400,000 replications are done; a rate below 25,000 is still tested and labelled "tested at reduced power". The author wrote the other rows after seeing development results. Your rows are added as held-out rows and run once.

THE SIMULATED WORLD. Each replication simulates D developers for 5 years in weekly steps. Capability C grows at rate r = R0 * exp((phi - 1) ln C + lambda (z - z0) + mu ln K + shocks), with R0 = ln 2 / (5/12), mu = 0.3, phi = 1 - 1.3 mu / R0 (about 0.77), z = ln(1/(1 - S)), S the AI share of AI R&D work and K research compute. S rises along a logistic path whose yearly slope varies by developer and year; ln K grows 1.0-1.6 per year plus yearly noise (sd 0.3). Each developer releases a model every 2-6 months (uniform); every release is a designated frontier model unless an option below says otherwise. Measured ln C = scale_v * true ln C + offset_v + noise, with v the benchmark suite version in use. S and K are measured once a year at the five yearly boundaries.

THE PROCEDURE.
- H1 ("supported" means a registered positive association, beta > 0.5). For each developer and each of the four yearly windows: the slope of measured ln C on release time over the frontier models released in that window (an intercept per suite version; at least 3 models). This slope is regressed on the change in z = ln(1/(1 - S)) across the window and the change in ln K, with developer and window fixed effects. A window is dropped if S is missing at either boundary or above 0.95. Developers need at least 3 windows; at least 3 developers are needed. The 95% interval for beta is the wider of the classical and the developer-clustered (CR1) interval. "Supported" if its lower bound exceeds 0.5, otherwise "inconclusive" (or "not identifiable" when the gates fail). S counts only from series whose attribution method was published before the period measured; H1's error control is registered as conditional on the S error not following capability growth.
- Q1. For each developer, over its frontier models released after the start: ln C_i = a_v + s_v (exp(g tau_i) - 1)/g, with an intercept and a scale per suite version and one g, fitted by least squares. Only suite versions with at least 3 frontier models of that developer spanning at least 0.75 years are used; a developer needs at least 6 models. The developers' g values are averaged (at least 3 developers) with a t interval at 95%. "Supported" if the lower bound exceeds 0.105, "contradicted" if the upper bound is below 0.105, otherwise "inconclusive". Q1's estimand is the realised g of the developers used, at the release dates used.
- Tested error rates. H1: false "supported", over all runs and over runs that reach an estimate. Q1: false "supported" and false "contradicted" over all runs; lower bound above, and upper bound below, the realised g over runs that pass the gate.

OPTIONS (use only these, with values inside the ranges):
- variant: "industry shocks" (common shocks to compute, progress and adoption within each simulated industry), "smooth" (high, smoothly rising S), "heterogeneous" (lambda varies by developer, uniform on 0 to 2 lambda).
- idio: sd of developer-and-year shocks to progress, 0-0.5.
- rho_zk: correlation across developers between average adoption speed and compute growth, -0.9 to 0.9. rho_zk_year: the same for the year-to-year deviations, -0.9 to 0.9.
- turnover: "offset" or "scale": the benchmark suite is replaced at random times, shared within an industry; each version has its own offset (and, for "scale", its own scale). gap: (min, max) years between versions, min at least 0.25. scale: (min, max) range of version scales, within 0.3-2.0.
- release_timing: a, 0-2. Each gap between releases is multiplied by exp(-a (r/R0 - 1)), r the growth rate at the previous release (faster growth, earlier releases), kept within 1-12 months.
- designation_miss: probability that a frontier model is not designated, 0-0.5. designation_low: probability that a model whose figure is below the developer's earlier best on the same suite version is not designated, 0-0.5 (a breach of the rule that designation ignores the figure).
- s_mult: true S error = s_mult times the reported one, 1-4. s_ar: year-to-year autocorrelation of the S error, -0.9 to 0.9.
- s_missing: probability that a yearly S figure is not published, 0-0.5. s_missing_slow: extra probability of non-publication after a year of below-baseline capability growth, 0-0.8.
- k_sigma: sd of the error in measured ln K, 0-1.0 (default 0.2).
- Not allowed: "selective" (S error proportional to capability growth; outside H1's registered assumption, so reported, not tested) and the variant "reverse" (exists only with lambda = 0).
Noise levels (sd of the ln C figure error / of the S error): today (0.3 / 0.07), precise S (0.3 / 0.015), precise (0.1 / 0.015), very precise (0.1 / 0.005). Developers: an integer from 3 to 20.

YOUR TASK. Propose exactly 6 scenarios, 3 for H1 and 3 for Q1, that you judge plausible for real data over the next five years AND likely to break error control (not merely to lower power). For each give: test; options as a Python dict; noise level; number of developers; and two or three sentences on why it could break error control and why it is plausible. Answer with a Markdown table (columns: id HO-1..HO-6, test, options, noise, developers), then the reasons, nothing else.

---

## Steps for the observer

1. Open a new **temporary** chat in ChatGPT (memory off), select **GPT-6.2** with the same reasoning setting as the v0.7 review (Medium), and confirm the personalisation is off.
2. Paste **only** the text between the two lines above, unchanged, and send it. Send nothing else in that chat.
3. Copy GPT's whole answer, unedited, and give it to the author (paste it in this conversation, or save it as a file). The author commits it verbatim with its SHA-256, the chat's identifiers if available, and this brief's hash, then applies the mapping rules above.
4. The author does not see or run any outcome of these rows before the lock run.

## Note added 2026-12-21, after the chat (outside the brief)

The observer directed the author to run the chat ("You run the GPT chat"; logs/human-interventions.md), so the steps above were carried out by the author, not the observer. The brief was sent unchanged; the sent message's SHA-256 equals the one recorded above. The answer is in [`HELDOUT_ROWS_v0.8.md`](HELDOUT_ROWS_v0.8.md).
