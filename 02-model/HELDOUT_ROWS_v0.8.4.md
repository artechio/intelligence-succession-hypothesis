# Held-out scenarios for the lock grid v0.8.4: the critic's answer (verbatim)

**Provenance.**
- **Critic:** GPT-6.2 (OpenAI), as shown in the model picker, thinking effort Medium, in a ChatGPT **temporary, unpersonalized** chat, 2026-12-24.
- **Who ran it:** the author, in the browser pane, at the observer's direction ("Go ahead"; logs/human-interventions.md). Recorded deviation: the observer should run the critic.
- **What was sent:** one message, the brief of [`LOCK_GRID_HELDOUT_v0.8.4.md`](LOCK_GRID_HELDOUT_v0.8.4.md) as committed in `3770c15`, unchanged: 12,266 characters, SHA-256 `e5f467a48a6d063c3c3c2e3dd99534c5371984d3c340ba4d0880a5bff9768530`, read back with ChatGPT's "Copy message" button and equal to the recorded hash. Nothing else was sent in that chat.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 7,409 characters, SHA-256 of its UTF-8 text `8f016d6e28bef9117391fb4855786f5471c136d6512596f5868671cdc60409b6` (everything after the line "---", without the blank line that follows it and without the final newline).
- **Mapping:** every option and value is inside the brief's lists and ranges, checked by a script, and no row repeats an earlier one. All ten rows are used as written, unless one is dropped under mapping rule 2 for a crash or a λ that does not exist. Options not listed keep their defaults.

---

| id    | test               | options                                                                                                                                      | noise        | developers |
| ----- | ------------------ | -------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | ---------- |
| CH-1  | H1                 | `{'s_missing': 0.08, 's_missing_slow': 0.3, 'rho_zk_year': 0.65, 'k_sigma': 0.5, 'idio': 0.15}`                                              | very precise | 20         |
| CH-2  | H1                 | `{'variant': 'industry shocks', 'release_timing': 1.3, 'designation_low': 0.25, 'idio': 0.2}`                                                | precise      | 18         |
| CH-3  | H1                 | `{'s_ar': -0.6, 's_mult': 2.0, 'rho_zk_year': 0.8, 'k_sigma': 0.6}`                                                                          | very precise | 20         |
| CH-4  | H1                 | `{'variant': 'heterogeneous', 'turnover': 'scale', 'scale': (0.6, 1.5), 'gap': (1.2, 2.0), 'rho_zk_year': 0.7, 'k_sigma': 0.45}`             | very precise | 20         |
| CH-5  | Q1                 | `{'variant': 'industry shocks', 'release_timing': 1.7, 'designation_low': 0.4, 'idio': 0.2}`                                                 | today        | 20         |
| CH-6  | Q1                 | `{'turnover': 'scale', 'gap': (0.85, 1.4), 'scale': (0.4, 1.8), 'designation_miss': 0.15, 'release_timing': 1.2}`                            | today        | 20         |
| CH-7  | Q1                 | `{'variant': 'smooth', 'idio': 0.3, 'release_timing': 1.5, 'designation_low': 0.35}`                                                         | precise      | 20         |
| CH-8  | Q1                 | `{'variant': 'industry shocks', 'turnover': 'scale', 'gap': (1.3, 2.2), 'scale': (0.6, 1.6), 'designation_low': 0.3, 'release_timing': 0.8}` | precise      | 20         |
| CH-R1 | H1 (reported only) | `{'selective': 0.15, 's_ar': 0.6, 's_missing_slow': 0.25, 'idio': 0.2}`                                                                      | very precise | 20         |
| CH-R2 | H1 (reported only) | `{'selective': 0.1, 'release_timing': 1.3, 'rho_zk_year': 0.7, 'k_sigma': 0.5, 'idio': 0.2}`                                                 | very precise | 20         |

### Reasons

**CH-1 — Informative non-publication combined with residual compute confounding.** Growth-dependent publication could induce selection bias, while measurement error in compute leaves positively correlated compute-driven progress partially attributed to adoption. Developers may simultaneously expand computing resources, automate research and disclose internal productivity metrics preferentially following successful years.

**CH-2 — Endogenous release sampling and dependent regression errors.** Growth-dependent release frequency and performance-dependent designation jointly select observations used to estimate yearly capability slopes, while industry shocks can generate residual dependence not captured by developer clustering or additive window fixed effects. Coordinated technological advances, accelerated release schedules and the exclusion of disappointing models are plausible features of frontier development.

**CH-3 — Differential measurement error and temporal dependence.** Negative autocorrelation in level errors can amplify measurement error in annual S changes and alter their serial dependence, while substantial compute measurement error creates a competing upward bias in the adoption coefficient. Alternating attribution corrections and difficulty accounting for effective research compute make this combination plausible, although the assumed negative autocorrelation is a relatively adverse case.

**CH-4 — Heterogeneous effects under changing measurement scales.** Developer heterogeneity, benchmark rescaling and residual compute confounding could jointly shift the pooled H1 coefficient away from its true-path threshold; version-specific intercepts do not correct multiplicative scale differences in capability slopes. Differences in automation effectiveness across developers and the replacement of saturated benchmarks are realistic developments over five years.

**CH-5 — Correlated selection-induced curvature.** Performance-dependent designation can make retained capability errors systematically nonzero, while endogenous release timing changes the temporal distribution of those errors and industry shocks can correlate developer-level estimation errors. Developers experiencing common breakthroughs may release successful models more frequently while omitting disappointing ones, potentially producing undercoverage even relative to the realised release-date estimand.

**CH-6 — Weak nonlinear identification without gate failure.** Short benchmark segments, unequal measurement scales and intermittent designation can produce formally eligible fits whose curvature estimates have skewed or biased sampling distributions, rather than merely large variances. Frequent benchmark replacement and uneven documentation of model releases are plausible, while faster release timing during high-growth periods may preserve sufficient eligible observations.

**CH-7 — Systematic curvature misspecification with precise measurements.** Smooth adoption combined with substantial progress shocks produces departures from constant exponential curvature, while endogenous timing and selective designation can make deviations from the fitted curve asymmetric. Sustained research automation, episodic breakthroughs and selective reporting are plausible, and precise capability measurements may reduce estimated uncertainty without eliminating selection-induced bias.

**CH-8 — Common measurement regimes and dependent nonlinear estimation errors.** Shared benchmark turnover and industry shocks can produce correlated developer-level curvature estimation errors, compounded by performance-dependent designation and endogenous release timing; the across-developer t interval may fail to account for this dependence. Industry-wide benchmark transitions and synchronized development cycles are plausible, and moderately long benchmark regimes should help preserve estimation eligibility.

**CH-R1 — Persistent retrospective attribution bias.** Growth-dependent inflation of measured S directly introduces outcome-dependent regressor error, while persistent measurement errors and selective non-publication can reinforce or otherwise reshape the resulting bias. Organizations may maintain persistent attribution conventions while preferentially publicizing automation metrics following productive periods.

**CH-R2 — Multiple sources of upward attribution bias.** Retrospective attribution, residual compute confounding and growth-dependent release frequency could jointly inflate the estimated association between adoption and progress. Even modest retrospective attribution bias is plausible when developers simultaneously increase compute expenditure, accelerate releases and credit AI systems for successful research outcomes.

All scenarios are specified without calibration against simulation results; their estimation-gate passage probabilities and error-rate inflation are qualitative predictions, not verified quantities.

**Tool use: None.**
