# Rehearsal of the lock day

By the author, 2026-12-30. **Exploratory.** Nothing here is part of the lock, and `03-data/raw/` is still empty. The [steps 4 to 6 of the lock day](../../00-preregistration/LOCK_DAY.md) were run outside the repository, with the two files of 2026-12-27 (hashes in the [plan of the earlier check](ECI_CHECK_PLAN.md)) and L = 2027-01-05. The rules and [`lock_files.py`](../../03-data/scripts/lock_files.py) were committed before (`49cd790`).

**In short.** The steps work. On the day, with newer files, the numbers will differ.

| | Result |
|---|---|
| METR's list | 3 developers, the minimum: Anthropic (2026-09-22), Google DeepMind (2026-02-19), OpenAI (2026-09-03), each with the release date of its last measured model |
| Latest lock with three | 2027-02-19. For 2027-02-20 the program finds two and stops |
| Epoch's list | 17 developers, including all three of METR's |
| Models with both measures | 21 (rule: at least 10) |
| k | 4.66 ECI points per doubling, R² = 0.97 (rule: at least 0.8) |
| k by developer | Anthropic 4.18 (8 models), OpenAI 4.90 (11) |
| k by half | earlier 4.19 (10 models), later 5.55 (11) |
| Bend: change of the slope per doubling | +6% (95% interval −1% to +14%) |
| `prepare.py` on the empty files | 0 records, no error |

**What to notice**
- **Known before.** The author had calculated k = 4.54 with 20 of these models on 2026-12-27. New is GPT-5.6 Sol, which the rule for METR's figures brings in; the author saw its k only after committing the rule.
- **k is larger for later models.** This is descriptive and changes nothing (pre-registration §3.1), but it fits a bent scale, and shows again why the analysis on Epoch's index decides nothing (§4.2).
- **One figure is weak by METR's own words:** it does not consider its figures for GPT-5.6 Sol robust. The rule keeps it.
- *Corrected the same day:* the first version of the program left out the pooled horizons of METR's November update, which count for the list. The developers are the same; two dates changed.
- No trend over time and no growth rate was calculated.
- *Repeated 2026-12-31,* after Claude Mythos Preview was left out as not public (pre-registration §3.1): the same lists, 21 models and k. The starting points on Time Horizon 1.1 are 26 instead of 27.
- *Repeated again 2026-12-31,* with the [first public days](../../03-data/public_dates.csv) instead of the publishers' dates: the same developers, 21 models, k and 26 starting points. OpenAI's date on METR's list becomes 2026-07-09, because the day of GPT-6 Astra is not settled.
- ***Repeated 2026-12-31 after GPT-6.2's [check of the dates](../../05-critique/review-v0.9-dates-response.md); these numbers replace the table above.*** Same developers; OpenAI's date on METR's list is 2026-04-23. Models with both measures: 19. k = 4.56, R² = 0.97 (Anthropic 4.18 with 8 models, OpenAI 4.76 with 9; earlier half 4.20 with 9, later half 4.98 with 10). Change of the slope per doubling: +4% (95% interval −5% to +12%). Starting points: 25 on Time Horizon 1.1 and 14 pooled ones, entered here with an invented value. Latest lock: 2027-02-14; from 2027-02-15 the program stops because ByteDance's place depends on a day that is not settled.
- ***Repeated 2026-12-31 after GPT-6.2's [check of the pairs](../../05-critique/review-v0.9-pairs-response.md); these numbers replace those above.*** Same developers, same dates on METR's list. Models with both measures: 17. k = 4.52, R² = 0.98 (Anthropic 4.18 with 8 models, OpenAI 4.76 with 8; earlier half 3.88 with 8, later half 4.86 with 9). Change of the slope per doubling: +5% (95% interval −4% to +14%). Starting points as before. Latest lock: 2027-02-14.
- ***Repeated 2026-12-31 after the observer's "Approve all four" (pre-registration §3.1); these numbers replace those above.*** Same developers; Z.ai's place on Epoch's list now comes from GLM-5.3-Flash (2026-08-26). Models with both measures: 16. k = 4.46, R² = 0.97 (Anthropic 4.18 with 8 models, OpenAI 4.64 with 7; earlier half 4.08 with 8, later half 4.95 with 8). Change of the slope per doubling: +7% (95% interval −3% to +16%). Starting points: 24 on Time Horizon 1.1 and 13 pooled ones, entered here with an invented value. Latest lock: 2027-02-14.
