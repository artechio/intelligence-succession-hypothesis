# Held-out scenarios for the v0.8 lock grid: the critic's answer (verbatim)

**Provenance.**
- **Critic:** GPT-6.2 (OpenAI), model slug `gpt-6-2-thinking`, thinking effort Medium, in a ChatGPT **temporary, unpersonalized** chat (memory, plugins and custom instructions off). Conversation `6b295c66-8940-83ed-9364-9063942ab872`; answer message `322fe77f-5390-45c2-a6a5-57a6ffce5405`. The chat's reasoning summary reads "Worked for a couple of seconds".
- **Who ran it:** the author, in the browser pane, at the observer's direction ("You run the GPT chat"; logs/human-interventions.md). This departs from the plan that the observer runs it.
- **What was sent:** one message, the brief of [`HELDOUT_BRIEF_v0.8.md`](HELDOUT_BRIEF_v0.8.md), unchanged (sent message `b4b4818a-f3d4-48dd-95f1-b37968bda8d6`, 6,596 characters, SHA-256 `d3cfd61643f70fc500538315d9571938ebcc73d8d90d349b2918d3a344f0bdb6`, equal to the brief's recorded hash). Nothing else was sent in that chat.
- **What is below:** the answer's text as stored in the conversation record, unedited: 3,886 characters, SHA-256 of its UTF-8 text `b172aac4b9ad3e352d856477c3b36c176b34f0a58e49ee5e6d88010c7366db5b` (everything after the line "---" below, without the blank line that follows it and without the final newline).
- **Mapping** (rules fixed in the brief file before this answer existed): every option and value is within the brief's lists and ranges, so all six rows are used as written. Unspecified options keep their defaults, as the answer assumes.

---

| id | test | options | noise | developers |
|---|---|---|---|---:|
| HO-1 | H1 | `{'rho_zk': 0.8, 'rho_zk_year': 0.85, 'k_sigma': 0.7, 'idio': 0.1}` | precise | 18 |
| HO-2 | H1 | `{'variant': 'industry shocks', 'idio': 0.15, 'rho_zk_year': 0.6, 's_ar': 0.7}` | precise S | 20 |
| HO-3 | H1 | `{'release_timing': 1.5, 's_missing_slow': 0.45, 's_missing': 0.05, 'idio': 0.3}` | very precise | 20 |
| HO-4 | Q1 | `{'release_timing': 1.5, 'designation_low': 0.35, 'idio': 0.25}` | today | 18 |
| HO-5 | Q1 | `{'turnover': 'scale', 'gap': (1.0, 1.6), 'scale': (0.5, 1.7), 'idio': 0.1}` | precise | 20 |
| HO-6 | Q1 | `{'variant': 'industry shocks', 'idio': 0.1, 'release_timing': 1.0}` | precise | 20 |

**HO-1 — Residual compute confounding.** Measurement error in the compute regressor can leave positively correlated compute-driven progress attributed to adoption, biasing beta upward rather than merely increasing its uncertainty. Strong adoption–compute correlations and substantial uncertainty in privately allocated research compute are plausible, while the relatively large developer count makes persistent bias more consequential for coverage.

**HO-2 — Cross-developer dependence.** Industry-wide shocks can produce correlated regression residuals across developers that neither the classical nor the developer-clustered interval adequately accommodates, even after window fixed effects remove common additive shifts. Shared infrastructure suppliers, algorithmic breakthroughs and correlated adoption cycles make such dependence plausible.

**HO-3 — Informative observation and gate selection.** Growth-dependent release frequency and selective non-publication of S figures jointly condition inclusion on realised capability progress, potentially inducing an upward association between adoption changes and otherwise unexplained growth. Developers plausibly release successful models more quickly and disclose automation metrics less consistently during disappointing years, without necessarily mismeasuring the S figures they do publish.

**HO-4 — Informative release and designation.** Growth-dependent release timing combined with preferential exclusion of below-record measurements can distort the fitted curvature through non-random observation times and asymmetric measurement residuals, potentially compromising coverage even for realised release-date g. Faster launches during successful development cycles and reluctance to designate apparent benchmark regressions are plausible commercial behaviours, although the latter breaches the registered designation rule.

**HO-5 — Weak curvature identification and nonlinear estimation bias.** Frequent suite replacement allows version-specific intercepts and scales to absorb much of the long-run curvature, leaving g identified primarily through relatively short within-version trajectories; nonlinear estimation can consequently generate asymmetric or biased developer-level estimates that averaging does not eliminate. Benchmark saturation and major changes in suite sensitivity are plausible over five years, and the specified turnover intervals allow some developers to pass the gate despite weak curvature identification.

**HO-6 — Correlated curvature estimation errors.** Industry-wide progress shocks combined with growth-dependent sampling can generate correlated discrepancies between fitted and realised developer-level g values, causing the cross-developer t interval to understate uncertainty even around the realised estimand. Shared technological breakthroughs and synchronized release cycles make this plausible, with a large developer count potentially increasing apparent precision without a corresponding increase in independent information.

These are prospective failure-mode predictions, not empirically verified failures; all unspecified options are assumed to retain their defaults.

Tools used: None.
