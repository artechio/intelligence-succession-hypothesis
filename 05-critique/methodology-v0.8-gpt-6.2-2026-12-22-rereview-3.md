<!--
PROVENANCE (added by the author; not part of the critique)

Critic:        GPT-6.2 (model slug "gpt-6-2-thinking"; thinking effort "Medium"), OpenAI, via
               chatgpt.com
Date:          2026-12-22
Type:          Third methodology re-review of PR #2 at design v0.8: the response to the second
               v0.8 re-review, the observer's two decisions on it, and the follow-up work (the
               per-developer table, exclusion counts in the parity test, three post-hoc
               diagnostics)
Reviewed:      PR #2 at commit 7278ab616801743ed0f064a9fe24fcefcb42a8cb (branch
               methodology-v0.3), pushed before the prompt was sent.
Archive:       ish-7278ab616801.bundle, 884,656 bytes, SHA-256
               5f6db83098ae7440a4f5991ff5d0ea90d247d7eb484f053c6143e7181544d710, made with
               git bundle create from the branch at 7278ab6, verified with git bundle verify,
               and checked by the author by cloning it, checking out 7278ab6 and running the
               rule tests (22 pass). Attached to the prompt message; ChatGPT's stored message
               lists it with the same size. Same contents as the previously approved upload
               (the repository history, with commit author lines already public on GitHub),
               plus this session's later commits. The critic reports that it verified the
               hash, checked out the commit and ran the 22 rule tests; it started but did not
               finish the parity script and the smoke run, and did not run the full grid.
Prompt:        05-critique/CRITIC_BRIEF.md, "Methodology re-review prompt" as of 7278ab6, with
               only <PR URL>, <COMMIT SHA>, <FILE LIST> (git diff --name-only 8becb23 7278ab6,
               21 paths), <CRITIQUE FILE> (methodology-v0.8-gpt-6.2-2026-12-22-rereview-2.md)
               and <ARCHIVE> filled in: 5,566 characters, SHA-256 b58526d82ae9dc3e...
               The message as ChatGPT stored it (message 7f2e4b5c-4b37-4253-9639-1217aecfb579,
               5,958 characters) is that prompt in Markdown form: the composer turned the three
               URLs into [url](url) links, escaped some punctuation ("1\.", "\`", "\*", "\#";
               19 escapes) and wrote leading spaces as "&#x20;" (20 times). Undoing exactly
               these three changes gives the filled-in prompt character for character. Earlier
               runs stored the prompt verbatim; the difference is the composer's, and the text
               the critic read is the same.
Setting:       ChatGPT Temporary chat, "Unpersonalized" (ignores memory, plugins and custom
               instructions), opened in that state from the start. Model picker: GPT-6.2
               (checked), thinking effort Medium. The interface reported "Worked for 1m 59s";
               the conversation record holds 8 tool (code-execution) messages.
Who ran it:    The author, in the browser pane, at the observer's direction ("Go ahead", which
               included a further GPT-6.2 review).
               PROTOCOL DEVIATION: CRITIC_BRIEF.md says the observer runs the critic. Recorded
               in logs/human-interventions.md and session log 003.
Transcription: Not converted. The text below is GPT's own Markdown, read from ChatGPT's stored
               copy of the conversation (conversation 6b2ad782-6034-83eb-9f2e-b61517edcc9c,
               message 51d8ae15-684d-43ef-a670-d1abf1e1fae0). The author copied it out in
               five pieces of up to 9,500 characters; each piece's SHA-256 was compared with
               the same piece hashed inside the page, and the joined text with the whole
               message.
               Omitted: a progress note GPT posted before starting (message 8bd84b6b-...:
               "I'll verify the bundle and pinned commit first, then compare the earlier
               findings against the revised design, inspect the lock history, and run the
               available tests and simulation checks."), the code-execution messages and their
               outputs (not exported), and a second, hidden stored message (9122965b-...) that
               is an exact copy of this message from "## New findings" to the end.
               Known artefacts: ChatGPT's rich-display markup is kept as written ("<box>",
               "<card>", "<row>", "<svg ...>", "<icon>", "{#each ...}" and similar blocks).
SHA-256 of the critique body below (UTF-8, everything after this comment):
               260d27bd5a3214a149ebdb17cde23bfc7d369a4a1d198d22fe577861e3a50d13
               It matched the hash computed inside the page.
-->
## Critic identity

| Field | Details |
|---|---|
| Model | GPT-6.2 |
| Vendor | OpenAI |
| Date | 2026-12-22 |
| Role | Independent cross-vendor methodological critic |
| Author under review | Claude Opus 5.5 (Anthropic), as declared by the project |
| Pull request | #2 |
| Reviewed commit | `7278ab616801743ed0f064a9fe24fcefcb42a8cb` |
| Previous reviewed commit | `8becb23acf85cedf259de93511a16bc0ca30d5f7` |
| Web access | Available; the supplied repository archive is the primary source for this review |
| Python execution | Available; Python, NumPy and SciPy |
| Archive integrity | Independently verified |
| Repository checkout | Successful, at the exact requested commit |

The SHA-256 of the supplied Git bundle independently matches the expected value:

```text
5f6db83098ae7440a4f5991ff5d0ea90d247d7eb484f053c6143e7181544d710
```

The repository was successfully cloned and checked out at the requested commit. The expected warning about the missing remote HEAD occurred.

The current revision's 22 collected automated rule tests all pass independently.

I distinguish between correcting an implementation defect, correcting an interpretation, and establishing the empirical validity of a research method. These are different achievements, and the review should not credit one as establishing another.

## Verdict

**Request major changes.**

The revision makes substantial progress: the cross-series designation defect is corrected, the zero-denominator lock rule is repaired at the specification level, negative H1 readings receive greater prominence, the limitations of the bias analysis are acknowledged, and the per-developer reporting table is implemented. I would not request another wholesale redesign merely to obtain a passing simulation grid. However, the new diagnostics strengthen the evidence that the attribution assumption is a central, unresolved identification problem, and reveal additional differences between the frozen simulator and the registered empirical procedure. Some of the revised reporting and calibration claims also require correction. The historical v0.8 simulation pass should be preserved, but it should not be equated with readiness to lock the entire research design.

## Earlier findings

### Findings from the second v0.8 re-review

The following assessments refer to the ten numbered findings in `methodology-v0.8-gpt-6.2-2026-12-22-rereview-2.md`, together with the additional simulation discrepancy identified in that review.

| Finding | Short title | Status | Reason |
|---|---|---|---|
| 1 | Bias analysis uses a residual affected by bias | Partly resolved | The revised §6.1 and report explicitly acknowledge that the perturbation cannot represent error aligned with measured ΔZ. The new development diagnostic provides evidence of the limitation. The underlying identification problem remains. |
| 2 | Perturbed errors need not represent feasible attribution histories | Resolved | The revised text and executable report explicitly describe the analysis as perturbing a regression column without enforcing feasible boundary S values. This resolves the interpretive claim, not the feasibility problem itself. |
| 3 | Conversion into S percentage points is first-order | Resolved | Z-scale uncertainty is now the primary quantity. The S-points conversion is explicitly described as a first-order, window-level equivalent. |
| 4 | Search does not establish the smallest tipping point | Resolved | The report now describes the first tipping point detected in the searched range, rather than a mathematically established global minimum. |
| 5 | Inconsistent frontier designations across capability series | Resolved | `prepare.py` now checks designation consistency across both series. The new regression test is present and passes. |
| 6 | Zero-denominator rates incorrectly pass | Resolved | §6.6 and the lock-grid addendum classify these rates as not assessable and make them block locking. The historical simulator retains the original rule, explicitly disclosed. This creates a separate implementation qualification discussed below. |
| 7 | H1 threshold only approximately calibrated | Partly resolved | The new diagnostic quantifies calibration uncertainty and local sensitivity of rejection rates. However, its second part still calibrates on population seed 1 rather than correcting the population-level calibration discrepancy. |
| 8 | Release-span coverage mischaracterised | Resolved | The report and §6.2 now call it observed release-span coverage and explicitly distinguish it from continuous observation or unpublished-model coverage. |
| 9 | Negative H1 results receive less weight | Partly resolved | `h1_reading()` now handles intervals wholly below 0.5, and §7.3 requires equal prominence. Formal decision asymmetry remains, and some synthesis-table wording still suppresses information conveyed by the new readings. |
| 10 | Pre-lock obligations incomplete | Partly resolved | The per-developer table and three development diagnostics are present. Secondary-series calibration and other §10 requirements remain outstanding. |
| S5 | Missing S incorrectly counted as capped S | Partly resolved | The discrepancy is documented and the parity test has been expanded. The simulator still contains the original classification. The author's case that the published cap shares are unaffected is plausible and consistent with the stated reporting scope. |

**Assessment of the ten numbered findings:** six resolved and four partly resolved. The additional simulation discrepancy is partly resolved.

A resolved interpretive finding does not mean that the statistical weakness giving rise to it has disappeared.

### Inherited findings from the first v0.8 re-review

The preceding re-review also carried forward twelve earlier findings. My assessment of the relevant outstanding issues is as follows. This is not a new exhaustive audit of every historical implementation.

| Finding | Short title | Status |
|---|---|---|
| 1 | Selective attribution can produce false H1 support | Partly resolved |
| 2 | H1's conditional interpretation | Resolved |
| 3 | Q1 exclusions and loss of coverage | Partly resolved |
| 4 | Zero-denominator passes | Resolved at specification level |
| 5 | Overstatement of grid acceptance | Resolved |
| 6 | Exact versus approximate stopping-rule probability | Resolved |
| 7 | Held-out scenarios omit central weaknesses | Partly resolved |
| 8 | Frontier designation does not establish exogeneity | Resolved as an interpretive correction |
| 9 | Reliability is not measurement validity | Resolved as an interpretive correction |
| 10 | H1 outcome asymmetry | Partly resolved |
| 11 | Q1 interpretation exceeds its estimand | Resolved |
| 12 | Symmetric treatment of vendor conflicts | No new vendor-specific favouritism established |

The most important substantive improvement in the current revision is not another passing result. It is the author's explicit acknowledgement, backed by the new development diagnostic, that the H1 bias analysis cannot establish robustness to the particular attribution bias that threatens H1.

## New findings

### 1. The bias diagnostic confirms that the proposed sensitivity measure cannot distinguish genuine effects from selective attribution

**Location:** §6.1; `diag_v08_bias_analysis.py`; `diag_v08_bias_analysis.log`.

**Severity: Major**

The new diagnostic is scientifically useful, but its results deserve more prominence than a completed checklist item.

The following figures are taken from the committed diagnostic log, not an independently reproduced execution of that diagnostic.

| Scenario | Support rate | Median tipping-error / reported SE |
|---|---:|---:|
| Threshold effect, no selective attribution | 1.36% | 0.39 |
| Selective attribution ×0.02 | 2.12% | 0.46 |
| Selective attribution ×0.05 | 3.37% | 0.39 |
| Industry and developer shocks, no selective attribution | 1.54% | 0.44 |
| Selective attribution ×0.25, with shocks | 6.76% | 0.74 |
| Selective attribution ×1, with shocks | 4.13% | 1.04 |
| Genuine effect, β approximately 0.7 | 3.15% | 0.35 |

<box gap={2}>
  <text weight="medium" size="sm">Median tipping-error relative to reported measurement uncertainty</text>
  <caption>Higher values could misleadingly suggest greater robustness.</caption>
  {#each [{n:"No selective attribution",v:0.39},{n:"Selective ×0.02",v:0.46},{n:"Selective ×0.05",v:0.39},{n:"Shocks, no selective attribution",v:0.44},{n:"Shocks, selective ×0.25",v:0.74},{n:"Shocks, selective ×1",v:1.04},{n:"Genuine larger effect",v:0.35}] as r}
    <box gap={1}>
      <row align="center">
        <text size="sm">{r.n}</text>
        <spacer/>
        <text size="sm" weight="medium" tabularNums>{r.v.toFixed(2)}×</text>
      </row>
      <box height={13} radius="sm" background="surface-tertiary">
        <box height={13} radius="sm" background="#6489A9" width={`${r.v/1.1*100}%`}/>
      </box>
    </box>
  {/each}
  <caption>Source: committed post-hoc diagnostic log. Comparisons are conditional on supported runs.</caption>
</box>

The strongest selective-attribution scenario has the largest median tipping ratio. The genuine larger effect has one of the smallest.

The diagnostic therefore does not merely fail to detect certain biases. Its numerical result can potentially encourage greater confidence in results generated under stronger violations of the attribution assumption.

This is consistent with the earlier mathematical objection: the residual direction is orthogonal to the measured explanatory variable.

**Suggested fix:** Require the empirical report to present this failed discrimination diagnostic alongside the tipping-point result. A reader should not have to inspect a development directory to discover that a larger tipping ratio is not evidence of more credible attribution.

Do not turn the tipping ratio into a validity threshold.

### 2. The bias diagnostic's screening step limits its reported support rates

**Location:** `02-model/dev_v08/diag_v08_bias_analysis.py`, function `one()`.

**Severity: Minor**

The diagnostic first calculates H1 using the continuous-time simulator. It converts a replication into the empirical data format and evaluates the preparation and confirmatory scripts only if the simulated lower bound exceeds `SCREEN`.

Consequently, not every replication is evaluated under the empirical procedure.

The reported support rate is calculated as the number supported after this screening divided by the total number of replications.

The revision separately establishes that rounding release dates can change H1 decisions. Unless the screening threshold is proved to include every replication that could become supported after rounding and preparation, the resulting rates are not necessarily exact support rates for the empirical pipeline.

This does not invalidate the principal conclusion about the residual-direction diagnostic.

**Suggested fix:** Either demonstrate that the screening cannot omit supported empirical results, validate the screening against an unscreened sample, or explicitly label the rates as screened estimates.

### 3. The higher-precision calibration diagnostic does not actually recalibrate the boundary

**Location:** §6.6; `diag_v08_calibration.py`, particularly `part_a()` and `part_b()`; corresponding log.

**Severity: Major**

Part A estimates the population-level calibration discrepancy:

| Data-generating process | β, seed 1 | Mean β, 20 populations | Estimated λ correction |
|---|---:|---:|---:|
| Main model | 0.5001 | 0.5039 | −0.0039 |
| Industry and developer shocks | 0.5000 | 0.5116 | −0.0110 |

This is a valuable improvement.

However, Part B continues to use:

```python
lam = ps.solve_lam(target, "beta", dgp)
```

It does not apply the higher-precision population calibration from Part A.

Thus the nominal targets 0.490, 0.495, 0.500, 0.505 and 0.510 are still targets relative to the original calibration population.

For example, the industry-and-developer-shocks row labelled β = 0.500 uses a λ whose estimated population β is 0.5116.

The diagnostic demonstrates that small changes in λ produce relatively small changes in support rates. It does not independently establish the rejection rate at the accurately calibrated population null.

There is also a terminology problem: at a true β above 0.5, support is not false support. Part B labels support rates for targets above 0.5 as false support.

**Suggested fix:** Correct the terminology. Either recalibrate using multiple populations or describe Part B explicitly as local sensitivity around the original seed-1 calibration. Use "support rate" for the above-threshold scenarios.

The existing results suggest that correcting this issue is unlikely to reverse the historical grid verdict, but that is not equivalent to executing the corrected calculation.

### 4. The estimated calibration discrepancy is presented too broadly

**Location:** `02-model/README.md`, checklist; §10 of the pre-registration.

**Severity: Minor**

The revised model page describes the threshold rows' true β as 0.504–0.512.

The new diagnostic evaluates two particular data-generating processes. It does not perform the same twenty-population calibration for every threshold scenario in the lock grid.

Furthermore, the reported means are estimates of population coefficients, not exact population coefficients.

**Suggested fix:** Limit the numerical claim to the two examined data-generating processes and describe these figures as estimated population means.

### 5. The consecutive-measurement discrepancy is correctly understood, but it does not establish exact implementation equivalence

**Location:** §3.4, §6.1; `diag_v08_consecutive.py`; `power_simulation.py`.

**Severity: Minor**

The author discovered that the frozen simulator does not implement validity check 5: at least four consecutive yearly measurements.

I agree with the author's mathematical argument concerning the current primary H1 gate.

There are five yearly boundaries and four potential windows. A developer needs at least three eligible windows. Without four consecutive valid boundaries, a developer cannot supply three adjacent-boundary windows.

Therefore, the omitted check cannot allow a developer who would otherwise fail the consecutive-measurement rule to pass the primary H1 gate.

The author's committed diagnostic additionally reports identical support counts:

| Row | Replications | Supported, frozen | Supported, check applied |
|---|---:|---:|---:|
| H1-25 | 30,000 | 387 | 387 |
| H1-26 | 25,000 | 297 | 297 |
| HO-3 | 25,000 | 266 | 266 |

This is sufficient to explain why this particular discrepancy need not invalidate the historical decision-rate results.

It is not sufficient to say that the simulator implements the registered procedure exactly. Its exclusion classifications differ, and a future sensitivity analysis with a different eligibility gate might not share the invariance.

**Suggested fix:** Retain the frozen simulator unchanged as a historical artifact. Clearly distinguish decision equivalence from procedure equivalence, and require the consecutive-measurement check in any future simulator revision.

### 6. Calendar rounding has a demonstrated effect on the primary decision

**Location:** §6.1; `power_simulation.py`; parity tests.

**Severity: Major**

The revision discloses a particularly important numerical discrepancy:

> In a few runs the rounding moves a release across a window boundary and changes the H1 estimate.

The reported development result is that eight of 198 simulated supported runs became inconclusive after release-date rounding.

That is:

\[
\frac{8}{198}=4.04\%.
\]

This is a conditional decision-disagreement rate among those initially supported runs. It is not a four-percentage-point change in the unconditional false-support rate.

Nevertheless, the finding establishes that continuous-time and day-rounded implementations can reach different primary decisions.

The expanded parity test shows agreement when both programs receive equivalent rounded input. It cannot establish that the original continuous-time lock grid validates the empirical decision procedure without qualification.

There may also be transitions in the opposite direction: from inconclusive to supported.

**Suggested fix:** Measure the decision-transition matrix in both directions, including at the threshold scenarios. If the discrepancy is material, perform a separately documented validation of the actual calendar-based procedure, retaining the original grid and its historical results.

### 7. The per-developer table introduces intervals with weaker statistical justification

**Location:** `04-analysis/confirmatory.py`, `per_developer_slopes()`; §6.1.

**Severity: Major**

The new per-developer table estimates developer-specific ΔZ coefficients in a pooled regression with common controls and fixed effects.

The implementation uses the classical covariance estimator:

\[
\widehat{\operatorname{Var}}(\hat b)
=\hat\sigma^2(X^\top X)^{-1}.
\]

The code explicitly explains that a developer-clustered interval is not possible for a coefficient effectively identified by one developer.

That is a reasonable explanation of the computational choice, but it does not justify interpreting the resulting intervals as having reliable 95% coverage.

The primary H1 procedure was deliberately designed to address within-developer dependence. The per-developer table returns to classical intervals despite the same potentially dependent yearly observations.

The problem is particularly acute with three or four observations per developer.

Pooling residual variance across developers does not establish independence within a developer or common residual variance across developers.

**Suggested fix:** Label these as model-based classical intervals, conditional on their covariance assumptions, with coverage unvalidated. They should not be used to declare a particular developer more supportive of ISH than another.

I support retaining the table as descriptive reporting.

### 8. The per-developer table can misrepresent which windows entered the primary regression

**Location:** `per_developer_table()` and the corresponding Markdown report.

**Severity: Minor**

The function computes each developer's eligible windows separately:

```python
own_recs, dropped, with_slope = h1_windows(...)
```

It then assigns:

```python
windows_used=len(own_recs)
```

A developer with two otherwise usable windows is outside the H1 gate. The primary regression uses none of that developer's windows, but the table can describe two as "windows used".

The separate `in_gate` column helps, but does not remove the ambiguity.

There is a similar issue with the source tags: these describe the boundary measurements associated with locally usable windows, not necessarily measurements entering the primary H1 regression.

**Suggested fix:** Distinguish windows eligible before the developer gate from windows entering the fitted regression. Apply the same distinction to the source-tag description.

### 9. The synthesis table still contradicts the new negative-evidence policy

**Location:** §7.3.

**Severity: Major**

The equal-prominence rule is a substantial improvement. It specifically requires negative H1 readings to appear alongside positive readings in the synthesis.

However, the interpretation table still states, for certain inconclusive H1 outcomes:

> the study cannot say whether this is associated with S

and:

> nothing can be said about S.

These statements are too broad when the measured interval lies wholly below 0.5 or wholly below zero.

The new registered reading explicitly states that something informative has been observed in such cases, even though no conclusion about the latent coefficient follows.

The distinction between observed and latent associations is essential. The table currently risks suppressing the former in order to avoid making an invalid claim about the latter.

**Suggested fix:** Ensure the synthesis instructions and every applicable interpretation-table cell are compatible with the new readings. The report should not describe precise negative observed evidence as an absence of information.

### 10. The schema's interpretation checklist is not fully updated

**Location:** `03-data/SCHEMA.md`, section 5.

**Severity: Minor**

The schema correctly records the cross-series designation fix and the revised release-span terminology.

However, it still describes the negative H1 reading as applying when the upper interval bound is below zero. It does not incorporate the new reading for intervals below 0.5.

The purpose of this section is specifically to tell critics which registered interpretations to check against the scripts.

A stale interpretation checklist therefore creates an avoidable discrepancy between specification documents.

**Suggested fix:** Synchronise the schema with §7.1, §7.3 and `h1_reading()`.

### 11. The repaired zero-denominator rule is not executable in the frozen simulator

**Location:** §6.6; `LOCK_GRID_v0.8.md`, final addendum; `power_simulation.py`.

**Severity: Minor for the historical grid; major if reused for a future lock grid.**

The observer's change is justified. A rate with no observations cannot establish an error-rate requirement.

I also agree that the original v0.8 verdict is unaffected, because the published grid contains no tested zero-denominator rates.

The current state nevertheless involves two different rules:

| Rule | Zero denominator |
|---|---|
| Historical frozen simulator | Pass |
| Current registered specification | Not assessable; blocks lock |

The repository discloses this difference appropriately.

Preserving the frozen executable is preferable to silently modifying the historical experiment. However, the current simulator cannot be presented as a general executable implementation of the revised lock rule.

**Suggested fix:** Maintain the distinction explicitly and require an executable test of the revised rule in any future lock evaluator.

### 12. The reliability calculation remains conditional on an error covariance model that the simulations themselves challenge

**Location:** §6.1; `noise_cov()` and `reliability()`; persistent S-error scenarios.

**Severity: Major methodological limitation**

The reliability rule is mathematically valid under its specified covariance assumptions.

But repeated attribution measurements may have persistent errors, shared organisational reporting practices, common classification methods, or growth-dependent bias.

The simulator expressly considers serially persistent measurement errors. Reported boundary-level standard errors alone cannot identify the corresponding covariance matrix.

Therefore, the descriptive reliability estimate cannot necessarily be interpreted as the actual reliability of the measured ΔZ variable.

The author has already corrected the stronger claim that reliability establishes validity. The remaining concern is whether it establishes even random-error precision under a realistic covariance structure.

**Suggested fix:** Keep reliability descriptive, explicitly conditional on the adopted covariance model, and distinguish assumed covariance from empirically established covariance. A covariance sensitivity analysis would be more informative than a single reliability value.

No reliability-based exclusion or decision rule should be reintroduced without further validation.

---

## Derivations checked

### 1. Changes to the mathematical model page

I compared `02-model/README.md` at `8becb23` with the requested commit.

**No mathematical equation on the model page has been added or changed.**

The changes consist of status information, review history, checklist updates and summaries of the new diagnostics.

Consequently, there is no new model-page equation requiring a fresh derivation under item 2 of the review request.

The additions elsewhere nevertheless raise several mathematical points worth checking.

### 2. Exact and first-order conversion from Z to S

The model defines:

\[
Z=-\ln(1-S).
\]

Its inverse is:

\[
S=1-e^{-Z}.
\]

For a perturbation δ:

\[
\begin{aligned}
S(Z+\delta)-S(Z)
&=(1-e^{-Z-\delta})-(1-e^{-Z})\\
&=e^{-Z}(1-e^{-\delta})\\
&=(1-S)(1-e^{-\delta}).
\end{aligned}
\]

Using the Taylor expansion:

\[
1-e^{-\delta}
=\delta-\frac{\delta^2}{2}+O(\delta^3),
\]

we obtain:

\[
\Delta S\approx(1-S)\delta.
\]

Thus the revised first-order wording is correct.

A perturbation of a window's ΔZ, however, cannot generally be interpreted as a unique perturbation of either boundary's S.

The revision now acknowledges this distinction.

### 3. Residual-direction perturbation

Let x be the measured ΔZ column after residualisation against the other regressors, and let y be the similarly residualised growth outcome.

The original regression satisfies:

\[
y=\hat\beta x+e,
\qquad x^\top e=0.
\]

Under the proposed perturbation:

\[
x_k=x-ke.
\]

The new coefficient becomes:

\[
\hat\beta(k)
=\frac{x_k^\top y}{x_k^\top x_k}.
\]

Substitution gives:

\[
\boxed{
\hat\beta(k)=
\frac{\hat\beta A-kB}{A+k^2B}
}
\]

where:

\[
A=x^\top x,\qquad B=e^\top e.
\]

The algebra is correct.

But an attribution error parallel to x is outside this perturbation family. A small fitted residual does not establish small attribution bias.

The new diagnostic provides empirical illustrations of precisely this limitation.

### 4. Consecutive-boundary eligibility

<card gap={3}>
  <text weight="medium">Five boundaries, four potential windows</text>
  <svg viewBox="0 0 340 177" width="100%">
    {#each [0,1,2,3,4] as n}
      <text x={32+69*n} y="14" fontSize="11" fill="currentColor" textAnchor="middle">B{n+1}</text>
    {/each}
    <text x="12" y="34" fontSize="11" fill="currentColor">Four consecutive valid boundaries</text>
    {#each [0,1,2] as n}
      <line x1={32+69*n} x2={32+69*(n+1)} y1="56" y2="56" stroke="#279568" strokeWidth="4"/>
    {/each}
    {#each [0,1,2,3,4] as n}
      <circle cx={32+69*n} cy="56" r="7" fill={n===4?"#B9B9B9":"#279568"}/>
    {/each}
    <text x="12" y="80" fill="#279568" fontSize="11">Three usable windows: can pass gate</text>
    <line x1="12" x2="328" y1="91" y2="91" stroke="currentColor" opacity=".15"/>
    <text x="12" y="111" fontSize="11" fill="currentColor">No four consecutive valid boundaries</text>
    <line x1="32" x2="101" y1="134" y2="134" stroke="#6489A9" strokeWidth="4"/>
    <line x1="239" x2="308" y1="134" y2="134" stroke="#6489A9" strokeWidth="4"/>
    {#each [0,1,2,3,4] as n}
      <circle cx={32+69*n} cy="134" r="7" fill={n===2?"#B9B9B9":"#6489A9"}/>
    {/each}
    <text x="12" y="158" fill="currentColor" fontSize="11">At most two usable windows: fails gate</text>
  </svg>
  <caption>Grey boundaries represent missing measurements. Other eligibility criteria may exclude additional windows.</caption>
</card>

If any internal boundary is missing, two neighbouring windows are lost.

If only an endpoint is missing, four consecutive boundaries remain.

Therefore, failure to obtain four consecutive valid measurements necessarily implies fewer than three usable adjacent-boundary windows.

The author's invariance argument is correct for the current gate.

### 5. Per-developer coefficient derivation

The pooled descriptive regression can be written as:

\[
r_{dw}
=\alpha_d+\gamma_w+\eta\Delta\ln K_{dw}
+\sum_j\beta_j I(d=j)\Delta Z_{dw}
+\epsilon_{dw}.
\]

Each developer receives its own slope. Compute has a common coefficient, with developer and window fixed effects retained.

The ordinary least-squares estimator is:

\[
\hat{\boldsymbol b}
=(X^\top X)^{-1}X^\top y.
\]

The implementation uses a least-squares solver and checks matrix rank before computing the classical covariance.

The reported intervals follow:

\[
\hat\beta_j
\pm t_{n-p,0.975}
\sqrt{\hat\sigma^2[(X^\top X)^{-1}]_{jj}}.
\]

This is algebraically correct.

The limitation identified in new finding 7 concerns the covariance assumptions and coverage, not the derivation.

### 6. Reliability of the residualised ΔZ column

Let \(M\) contain the nuisance regressors and let:

\[
P=I-M(M^\top M)^{-1}M^\top.
\]

For zero-mean measurement error u with covariance Ω:

\[
E[u^\top Pu]=\operatorname{tr}(P\Omega).
\]

If the measured ΔZ column is x, its residualised variance estimate is:

\[
s_x^2=\frac{x^\top Px}{n-p}.
\]

The expected contribution from measurement noise is:

\[
s_u^2=\frac{\operatorname{tr}(P\Omega)}{n-p}.
\]

Consequently:

\[
\widehat R
=1-\frac{s_u^2}{s_x^2}
=1-\frac{\operatorname{tr}(P\Omega)}{x^\top Px}.
\]

The implementation in `reliability()` follows this calculation.

For independent boundary-level Z errors with variance \(v_b\):

\[
\operatorname{Var}(u_{b+1}-u_b)=v_b+v_{b+1},
\]

while adjacent windows share the boundary with opposite signs:

\[
\operatorname{Cov}
(u_{b+1}-u_b,\,
u_{b+2}-u_{b+1})
=-v_{b+1}.
\]

This is the correct reason for accounting for shared boundary errors.

Persistent boundary-level errors introduce additional covariance terms. The formula remains valid with the correct Ω; the uncertainty concerns whether the assumed Ω adequately describes the empirical measurement process.

---

## Simulation checked

### 1. Independent execution

<box border radius="lg" padding={3} gap={3}>
  <row align="center">
    <icon name="check-circle-filled" color="success" size="xl"/>
    <box gap=0>
      <title size="xl" color="success" tabularNums>22 / 22</title>
      <caption>Collected rule tests passed</caption>
    </box>
  </row>
  <divider/>
  <row>
    <text>Archive checksum</text>
    <spacer/>
    <text color="success" weight="medium">Verified</text>
  </row>
  <row>
    <text>Commit checkout</text>
    <spacer/>
    <text color="success" weight="medium">Verified</text>
  </row>
  <row>
    <text>Standalone simulation parity</text>
    <spacer/>
    <text color="secondary">Not completed</text>
  </row>
  <row>
    <text>Complete smoke grid</text>
    <spacer/>
    <text color="secondary">Not completed</text>
  </row>
  <row>
    <text>Full Monte Carlo grid</text>
    <spacer/>
    <text color="secondary">Not reproduced</text>
  </row>
</box>

I executed:

```bash
python -m pytest -q 04-analysis/tests
```

The result was:

```text
...................... [100%]
22 passed in 1.35s
```

The standalone parity script is not included in those 22 collected tests. It has a separate executable `main()`.

I attempted both the standalone parity script and the smoke simulation, but did not obtain completed executions within the available tool execution window.

The smoke simulation produced preliminary calibration output, including:

| λ | Noise-free β | Population g |
|---:|---:|---:|
| 0.000 | 0.000250 | −0.001636 |
| 0.300 | 0.165969 | 0.051257 |
| 0.600 | 0.401246 | 0.095974 |
| 0.668091 | 0.465558 | 0.104997 |
| 0.702954 | 0.500128 | 0.109461 |
| 0.900 | 0.716913 | 0.132793 |

These agree, to the published rounding precision, with the corresponding true-estimand table in `power_results_v0.8.md`.

The calculated noise-free S-cap exclusion proportion was 0.0597, also consistent with the published 6.0%.

This is a partial numerical reproduction, not a reproduction of the lock-grid counts.

### 2. Does the simulator implement §6 exactly?

**No.** It implements the historical primary statistical decision procedure with several qualifications, but not every aspect of the current registered procedure.

| Component | Assessment |
|---|---|
| H1 annual windows | Implemented, subject to continuous-time versus calendar-day differences |
| Within-version window slopes | Implemented |
| S cap | Implemented; missing-S classification discrepancy |
| Consecutive-measurement validity check | Omitted; primary gate makes decisions invariant to this omission |
| Developer eligibility gate | Implemented |
| H1 fixed-effects regression | Implemented |
| Classical and clustered intervals | Implemented |
| H1 support threshold | Implemented |
| Q1 version eligibility | Implemented |
| Q1 version-specific intercepts and scales | Implemented |
| Q1 decision thresholds | Implemented |
| Revised zero-denominator rule | Not implemented in frozen executable |
| Negative H1 descriptive readings | Implemented in confirmatory reporting, not historical simulator |
| Bias-analysis reporting | Implemented separately |
| Per-developer reporting | Implemented separately |
| Calendar-day preparation | Not reproduced by the historical continuous-time grid |
| All registered sensitivity analyses | Not simulated |

Some of these differences are appropriate divisions between a simulator and a real-data pipeline. A simulator need not reproduce Markdown report formatting or every descriptive sensitivity analysis.

Others, particularly calendar alignment, concern the actual inputs to the primary decisions.

The correct claim is that the simulator evaluates the historical primary decision rules under its stated simulation assumptions. Exact equivalence with the complete current registered procedure has not been established.

### 3. Expanded exclusion-count parity test

The revised parity script explicitly addresses the distinction between the simulator's exclusion counts and the empirical pipeline's exclusion counts.

This is preferable to forcing two different classifications to agree artificially.

The author's reported 1,800-replication parity result and 559 simulator-only retained windows remain author-reported in this review. I did not finish an independent execution of the expanded standalone test.

The prior critic's independently executed parity result applies to the earlier commit, not automatically to this revised test.

### 4. Lock procedure and Git history

I inspected the histories and line-change statistics of all four lock-grid files.

| Grid | Grid commit | Executable freeze | Assessment |
|---|---|---|---|
| v0.5 | `4ef157c` | `cc0b0b1` | Grid precedes declared freeze |
| v0.6 | `d161411` | `1d95e9a` | Grid precedes declared freeze |
| v0.7 | `16fc553` | `16fc553` | Grid and freeze in same commit; disclosed |
| v0.8 | `3ee3e38` | `e4044c8` | Separate grid and freeze commits |

The v0.8 results were subsequently committed in `8074bcb`.

The current simulator has no differences from the v0.8 frozen simulator at `e4044c8`.

The simulator changes between the v0.8 grid commit and freeze concern documentation and comments. The prior review also independently verified that freeze.

The grid-file histories show the following subsequent additions:

| Grid | Added lines after initial commitment | Deleted lines |
|---|---:|---:|
| v0.5 | 0 | 0 |
| v0.6 | 34 | 0 |
| v0.7 | 7 | 0 |
| v0.8 | 16 | 0 |

I found no deleted lines in any lock-grid history.

This supports the author's claim that the original rules have been preserved and later corrections appended.

There are two qualifications. First, the v0.7 same-commit arrangement does not provide the stronger chronological separation of the other grids. Second, Git history establishes repository chronology, not independent proof that simulations had never been executed privately before the commits.

I found no evidence in the inspected history of an undisclosed retrospective deletion or replacement of a grid rule.

### 5. Is the change to the pass rule justified?

**Yes.**

The old rule allowed a conditional rate with denominator zero to pass. The new rule correctly treats it as unassessable.

For fixed positive n, the existing rule remains:

\[
k\leq F^{-1}_{\mathrm{Binomial}(n,0.025)}(0.999).
\]

The zero-denominator amendment does not alter any positive-denominator threshold.

Because the original v0.8 grid contains no zero-denominator tested rates, the amendment cannot change its historical acceptance verdict.

The amendment is stricter, scientifically justified, transparently appended and not designed to rescue an observed failed result.

I approve this particular methodological change.

However, the broader reduced-power rule remains weak as a demonstration of calibration.

A statistically underpowered test that fails to detect excessive error is not equivalent to positive evidence that error is acceptably controlled. The repository now acknowledges this limitation; it should remain prominent.

### 6. Numerical reconciliation

The numerical claims I checked against either the published results or the new committed diagnostic logs are summarised below.

| Claim | Assessment |
|---|---|
| 73 tested rows of 78 | Consistent with published grid summary and five reported-only rows |
| 220 tested rates | Consistent with published results and prior independent audit |
| 211 full-size rates and nine reduced-power rates | Consistent; not independently re-extracted in this review |
| No zero-denominator tested rates | Consistent with the prior independent arithmetic audit |
| λ approximately 0.703 at H1 threshold | Independently reproduced |
| λ approximately 0.668 at Q1 threshold | Independently reproduced |
| Main population β approximately 0.500 at λ = 0.703 | Independently reproduced for calibration population |
| Noise-free S-cap share approximately 6% | Independently reproduced |
| Population means 0.5039 and 0.5116 | Present in new calibration log |
| Consecutive-check diagnostic counts unchanged | Present in new diagnostic log |
| Bias diagnostic's median ratios | Present in new diagnostic log |
| 22 passing rule tests | Independently reproduced |
| Expanded 1,800-replication parity result | Not independently reproduced this time |
| 559 simulator-only retained windows | Author-reported; independent reproduction incomplete |
| Eight of 198 rounded-date decision changes | Author-reported; independent reproduction incomplete |

I did not complete a fresh programmatic extraction and verification of all 220 binomial acceptance thresholds in this review. The previous review performed that calculation, and the historical results file has not been revised by the current changes.

Nor did I reconcile every numerical quotation in the older model sections, pre-registration history and author response against all historical results and development files.

The requested exhaustive numerical audit therefore remains incomplete.

### 7. Data preparation and confirmatory scripts

The principal changes to `prepare.py` address the previously identified designation inconsistency.

The changes to `confirmatory.py` primarily concern descriptive outputs, interpretation and per-developer estimates rather than the primary H1 and Q1 thresholds.

My assessment of the revised components is:

| Component | Assessment |
|---|---|
| Cross-series designation consistency | Corrected; relevant new test passes |
| Per-developer slopes | Algebraically correct |
| Per-developer intervals | Classical assumptions; coverage not validated |
| Per-developer source tags | Implemented, with reporting ambiguity |
| Negative association reading | Implemented |
| Below-SESOI reading | Implemented |
| Prominence in generated report | Improved |
| Prominence in synthesis specification | Improved but internally inconsistent |
| Q1 observed release-span coverage | Corrected interpretation |
| Bias-analysis scale and search wording | Corrected |
| Reliability | Correct conditional calculation |
| Consecutive-measurement eligibility | Applied in preparation; omitted from frozen simulator |
| Schema interpretation checklist | Partially stale |

The 22 passing tests support the implementation claims they exercise. They do not constitute exhaustive coverage of every preparation rule, every sensitivity analysis or every interpretation in `SCHEMA.md`.

A complete line-by-line independent audit of §§3, 5 and 6 against the full preparation and analysis pipelines remains outstanding.

---

## Points of agreement

### 1. The author has responded constructively to criticism

The revision does not conceal the previous failed grids or remove their historical rules.

Several findings were accepted directly and corrected. The author also discovered an additional simulator discrepancy while extending the parity test and disclosed it.

These are positive features of the research process.

The post-hoc diagnostics are explicitly identified as post hoc. That distinction should be preserved.

### 2. Do not redesign the simulation merely to secure another passing grid

The project has already experienced multiple rounds of methodological revision against simulated failure scenarios.

Repeatedly altering the procedure in response to known simulations creates a risk of overfitting the validation environment.

I agree that the historical v0.8 grid should remain unchanged.

Further simulation work should address specific unresolved questions, especially actual calendar-based implementation and calibration accuracy, rather than restart the entire design solely to obtain a more favourable pass count.

### 3. A conditional H1 result is scientifically defensible if its limitations remain central

The following three claims must remain distinct:

**Observed association:** the measured variables have a positive or negative statistical relationship.

**Latent association:** the underlying research contribution and capability growth have a corresponding relationship, after accounting for measurement error.

**Causal succession mechanism:** AI participation itself accelerates the production of successor intelligence.

The proposed H1 analysis can address the first claim.

Under substantive assumptions, it may provide evidence concerning the second.

It cannot independently establish the third.

The attribution assumption is therefore not a routine technical qualification. It defines what the result can mean.

### 4. The new diagnostics strengthen the case for reporting uncertainty

The bias diagnostic shows that selective attribution is not reliably distinguished from genuine effects by the proposed tipping analysis.

The calibration diagnostic shows that the nominal boundary has finite-population estimation uncertainty.

The consecutive-measurement diagnostic establishes a useful decision-invariance result.

These are informative outcomes even though they do not establish the underlying Intelligence Succession Hypothesis.

A project designed to investigate ISH should regard such limitations as scientific results, not obstacles that must be removed before the hypothesis can receive consideration.

### 5. Vendor bias and cross-vendor independence

I found no clear new instance in the inspected revisions of framing that specifically favours Anthropic over OpenAI, or OpenAI over Anthropic.

The most important remaining framing bias is hypothesis-level rather than vendor-specific.

H1 is structurally capable of supporting the registered association but not formally contradicting it. The revised descriptive readings reduce this imbalance, but do not eliminate it.

That asymmetry could favour a positive narrative about AI's contribution to its own development regardless of which developer is involved.

There is no basis for assuming that Anthropic necessarily benefits from positive ISH findings, or that OpenAI necessarily benefits from negative findings. Both organisations could have competing commercial, scientific, reputational and safety-related incentives.

The same standard applies to this critique.

GPT-6.2 is an AI system made by an organisation potentially included in the study population. Cross-vendor criticism reduces some conflicts of interest but cannot establish methodological independence by itself.

The recurring deviation whereby the author operates the critic session, rather than the observer, should continue to be recorded. A verified repository bundle and pinned commit improve reproducibility considerably, but they do not remove the value of independent selection and recording of reviews.

### 6. What remains before locking

| Requirement | Status |
|---|---|
| Archive and commit integrity | Verified |
| Historical v0.8 simulator preservation | Verified |
| Lock-grid history remains append-only | Verified |
| Zero-denominator specification | Corrected |
| Cross-series designation defect | Corrected |
| Current rule tests | Passed, 22/22 |
| Per-developer table | Implemented; interpretation corrections needed |
| Bias-analysis limitations | Acknowledged and investigated |
| Calibration terminology and scope | Correction required |
| Negative H1 headline readings | Implemented |
| Negative H1 synthesis consistency | Correction required |
| Calendar-rounding decision equivalence | Not established |
| Expanded standalone parity reproduction | Outstanding |
| Complete smoke run | Outstanding |
| Full simulation-count reproduction | Outstanding |
| Exhaustive numerical audit | Outstanding |
| Exhaustive data-pipeline audit | Outstanding |
| Secondary ECI calibration and stability | Outstanding |
| Lock-date developer cohort | Outstanding; appropriately deferred until L |
| Required snapshots and lock-date documentation | Outstanding |

Not every outstanding item requires another revision of the statistical decision rules.

The developer cohort and certain secondary-series requirements depend on the eventual lock date. They should be distinguished from methodological defects that can be resolved now.

Likewise, independently reproducing the entire historical Monte Carlo grid would strengthen confidence in reproducibility, but failing to execute an 80-minute calculation within this review is not evidence that the published results are wrong.

### Final assessment

The previous review identified attribution bias as the central unresolved methodological problem. The current revision provides stronger evidence for that assessment.

In particular, the new bias diagnostic demonstrates that the residual-direction sensitivity measure can produce comparatively large tipping ratios under selective attribution. This result should constrain how any eventual positive H1 finding is interpreted.

The historical v0.8 lock-grid acceptance remains credible on its stated terms. The current revision also resolves several concrete implementation and reporting findings.

The remaining required changes are more targeted than those identified in earlier reviews: accurate calibration terminology, calendar-based decision validation, properly qualified per-developer intervals, consistent negative-evidence synthesis and completion of the registered pre-lock obligations.

**Review limitations and disclosures:** I verified the bundle, checked out the pinned commit, inspected the revision diffs and relevant source files, executed all 22 collected rule tests, examined the lock-grid histories and partially reproduced the numerical calibration results. I did not complete the standalone parity run, smoke grid, full Monte Carlo reproduction, exhaustive numerical reconciliation or complete line-by-line audit of every changed file and inherited rule. I relied on the supplied archive rather than the mutable GitHub branch. I distinguished author-reported development results from independently executed results, and treated the historical grid verdict separately from current design readiness. No repository files were modified.

**Final verdict: request major changes. Do not yet create the `prereg-v1` tag.**