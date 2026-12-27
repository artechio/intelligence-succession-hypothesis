# Response to the code audit of v0.9 (parts G and H)

By the author, 2026-12-27. Answers: [part G](audit-v0.9-gpt-6.2-2026-12-27-part-G.md), [part H](audit-v0.9-gpt-6.2-2026-12-27-part-H.md), [part H, second answer](audit-v0.9-gpt-6.2-2026-12-27-part-H-2.md). All defects were reproduced by the author.

**In short.** Eight defects, one of them known before. None is shown to change an H1 or Q1 outcome on realistic data. Four are fixed, each with a test that fails on the old code. Three are left as they are, because they sit in frozen code or in Q1's own calculation. The known one waits for the observer's decision, already on the list of pre-registration §10.

| Defect | Severity (critic) | Response |
|---|---|---|
| G1. `as_dates` moves a time within 10⁻⁹ of a day before midnight to the next day | Minor | **Left.** The grid program is frozen. The simulated times are random, so about one release in a billion is moved by one day; in 20 million random times none was. |
| G2. A run with an undefined Q1 target gets a number | Minor | **Known** (erratum 1 of [the grid's plan](../02-model/LOCK_GRID_Q1_v0.9.md)). It cannot occur in that grid. |
| H1. `check_outcome_path.py` says PASS after a line that replaces `decide_q1` | Major | **Fixed.** It now also compares every statement that acts on import, and refuses names defined twice. A test tries nine such tricks. It still cannot see what a changed function outside the path does when it runs; it lists those functions. No such line is in the current code. One new import (`re`, in `prepare.py`) is listed in the check as reviewed. |
| H2. The descriptive report loses all S figures when the data are read from files | Major | **Fixed.** A real mistake: with real data the table of S would have been empty. The author's test did not go through the files. The pipeline test now compares *everything* the program reports with the analysis in memory. |
| H3. Industry speed from fewer than three models | Minor | **Fixed:** at least three models and one residual degree of freedom, as for a single developer. |
| H4. A tiny positive industry speed can be lost to rounding | Major, numerical edge case | **Left** (observer's decision, 2026-12-27; known limit 11). It is in Q1's calculation. It needs developers whose growth cancels almost exactly while the others grow about 10¹⁶ times more slowly; in the one constructed case tried, the order makes no difference in four digits from 10⁻¹² on. |
| H5. An extremely small industry speed makes a developer drop out | Major, numerical edge case | **Left** (observer's decision, 2026-12-27; known limit 11). The same case; it needs a speed near 10⁻¹⁵⁴. |
| H6. Of two columns with the same name, the last wins silently | Major | **Fixed:** such a file is refused. This follows the observer's ruling of 2026-12-24 that malformed records stop the preparation. |

**H4 and H5 were for the observer to decide** *(decided 2026-12-27: option 1)*, because they are in Q1's calculation:
- *Option 1 (author's recommendation):* add them to known limit 11, which has the same kind of limits, and leave Q1 unchanged. The evidence is one constructed case and the size of rounding errors.
- *Option 2:* change Q1's calculation (exact summation and a rescaling), and run a new Q1 grid with new seeds.

**What the audit confirmed.** Part G: all 236 rates of the v0.9 Q1 grid counted again and equal; one block of 5,000 runs of a row with changing benchmark versions repeated exactly; all hashes match; the qualification shortcut never dropped a developer that Q1 would use (750 developers); λ found again for one H1 and one Q1 process, with fewer populations. Part H: Q1's fit equals an independent least-squares fit; the exact span and tied dates are treated as registered.

**The test of the period fix (known limit 10).** The critic read it and could not run it. It found the conclusion worded too strongly; [corrected](../02-model/bridge_h1_periods_results.md). The author ran the two cases it had asked for ([program](audit_v09_checks.py)): 0 differences in 966 comparisons.

**What stays open.** Both parts say "partial".
- Part G did all six steps, but not a line-by-line comparison with the whole pre-registration, nor tests of the parallel run and the writing of the report.
- Part H did not run the bridge test, did not look for a reversed Q1 outcome from H4 and H5, and did not test every branch of the report.
- The four fixes were tested by the author, not audited again.
