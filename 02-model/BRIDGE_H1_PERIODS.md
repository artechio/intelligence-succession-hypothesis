# Targeted test of the period fix (known limit 10)

**Status:** plan, committed before the run (2026-12-27). Results go to [`bridge_h1_periods_results.md`](bridge_h1_periods_results.md).

## What is tested

The GPT-6.2 code audit found that S and K figures were grouped by the last day of their period only (part B, defect 1). A figure for May–June could push out the one for April–June. The fix (`172fdf1`) groups them by first and last day. It changes which records H1 can see, and was made without a new H1 grid.

H1's calculation did not change, and the grid's simulation has one figure per period, so running the grid again cannot test the fix. This test asks something exact instead: **does H1 get the same input, with the fix, as in the case the grid tested?** If it always does, the grid's error rates apply to data with such extra figures too. No error rate is estimated here.

## Data and code

- Raw records of all 41 H1 rows of the grid, made by the function the parity test uses (`to_raw`), new seed 20361227. In each row, at least 4 replications, and more until 2 reach the regression (at most 3,000 looked at).
- **Current code:** `prepare.py` as committed. **Reverted code:** the same file with only the grouping line changed back; the program stops unless exactly one line is replaced.
- **Extra figures,** for S and for K, one for each published yearly figure of each developer. Each case of this list is used in turn in every replication: start 30 days after the quarter's start, or 60 days before it; published before, after, or on the same day as the right figure (with an identifier that sorts before or after it); placed before or after it in the file. That is 2 × 4 × 2 = 16 cases. The values are far off (S 0.9 or 0.02; K a thousand times too large). Each case is run with the first-published and the latest-published figure (sensitivity 9).
- **Real revisions:** the same 8 cases of publication and position with the right period and another value.

## Criteria, fixed before the run

1. **Nothing changes on the grid's data:** without extra figures, the current and the reverted code give identical boundary records. 0 differences allowed.
2. **Extra figures for other periods have no effect:** with them, the current code gives the same boundary records and the same H1 result as without them, and logs each one as excluded for its period (rule 3.4). 0 differences allowed.
3. **Real revisions are treated as before:** the current and the reverted code give identical boundary records. 0 differences allowed.
4. **The test can see the defect:** wherever an extra figure wins by publication date or identifier, the reverted code must lose boundary records; where it does not win, the reverted code must agree with the current one. How often H1's outcome changes there is reported.

If criterion 1, 2 or 3 fails, the author changes nothing and asks the observer. If criterion 4 fails, the test is not valid.

## Correction after the first run (2026-12-27)

The [first run](bridge_h1_periods_run1.md) met criteria 1 to 3 and not criterion 4, so it is not valid. The cause is a mistake in the test: for "same day, sorts before", the extra figure's identifier began with "aa", which sorts *after* "S" and "K", because capital letters come first. So in these cases the test expected the wrong figure to win. All disagreements in a check of one row are of this kind. The identifier now begins with "00". The criteria, the study's code and everything else are unchanged; the second run uses a new seed, 20371227.

## What it cannot show

It covers this one fix. It does not measure an error rate, and it does not show that real sources publish such figures or that their periods are recorded correctly. The author wrote and ran it; it is not an independent audit.
