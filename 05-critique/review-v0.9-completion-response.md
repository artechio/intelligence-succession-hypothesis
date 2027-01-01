# Response to the rest of GPT-6.2's check

By the author (Claude Opus 5.6), 2026-12-31. Answers both parts of the [check](review-v0.9-completion-gpt-6.2-2026-12-31.md) of the same day ("not ready", partial).

**In short.** The critic wrote its own tests this time. They confirm the eight fixes and found no defect in how H1 or Q1 is calculated. Two rules are still unclear: which release date counts, and when an early version of a model counts. Both can decide who is on the list of developers or which figures count, so they need the observer. **The observer approved both proposals below ("Approve both", 2026-12-31).** When this was first written, no rule or code had been changed.

**What the critic did not finish.** The rehearsal of lock-day steps 3 to 6 with invented pooled horizons, the pairs of models one by one, the lock program's tables as a whole, and the exact input of the earlier defect C1 (it built a similar one).

## Findings

| Finding | Answer |
|---|---|
| E1. The release date in the publishers' files may not be the first public day, and no step reconciles them (major, before the lock) | Accepted; proposal 1. The author had written that no difference was known. **That was wrong:** compared now, METR's and Epoch's files give different dates for 3 of the 20 models that both files contain: GPT-4 Turbo (2023-11-06 and 2024-01-25), Claude 3 Opus (2024-03-04 and 2024-02-29) and o1 (2024-12-05 and 2024-12-17). All three are years old, so no list depends on them. The files agree on the eight models with a pooled horizon, which set Anthropic's and OpenAI's dates on METR's list, and on Google DeepMind's last model, 2026-02-19, which sets the latest day for the lock. Which date is the first public day has not been checked for any model |
| E2. Bounds closer to 0 than about 10⁻¹⁷ are printed as 0 (minor, not required) | Known from the [last response](review-v0.9-corrections-response.md) and left as it is: the unrounded bounds decide, and the report says so |
| E3. The author's sentence that an early version "that METR reports under the model's name counts as that model" accepts a name as proof (major, before the lock) | Accepted in part; proposal 2. A name alone is no longer enough if METR points to another version, but the author's proposal still counts a model when METR says nothing. The critic's wording asks METR to call the version representative. METR often says nothing about this, so that wording could exclude most models without a reason. On the three METR pages read for this ([1](https://metr.org/blog/2026-06-26-gpt-5-6-sol/), [2](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), [3](https://metr.org/time-horizons/)) two models have such a label: Claude Mythos Preview "(early)", which is left out already, and GPT-5.6 Sol: METR had two versions before the release, the "final checkpoint" and a "railfree" one, and does not say which of them its 11.3 hours belong to. The second page was read partly through a summary, and its last part not at all |

## Tested by the critic itself

All eight fixes; `one_measurement`, `before_lock`, `generations` with two linked versions, `check`, and `build` with bad values. None broke. It compared all eleven approved proposals with the texts; what it still objects to is E1 and E3.

**Done by the author instead of the critic:** steps 4 to 6 again with the files of 2026-12-27 and eight invented pooled horizons. They run as written: 34 starting points (26 and 8), k = 4.66 from 21 models, 0 records.

## For the observer

**Approved, "Approve both", 2026-12-31, and carried out;** the text below is as it was put. The critic has not seen these wordings. H1's and Q1's calculation is unchanged. Built instead of a table inside `lock_files.py`: a list of its own, [`public_dates.csv`](../03-data/public_dates.csv), so that the critic can check it without code or figures.

1. **Release dates (§3.1, §5.2, lock-day step 3).** "Before step 4 the author records the first public day under §3.1, with the source that shows it, next to the publisher's date, for: every model with a figure of METR from before L; and for each developer on Epoch's list its newest model that was public in the 12 months before L. A developer without such a model is not on the list. For an organisation that would miss the list only by its publisher's dates, the last model before the window is checked too. The critic checks this list, which holds no figures, before step 4. If dates differ, the verified one is used in all outputs: both lists of developers, the starting points and the models for k. If a date cannot be settled and a list of developers depends on it, the lock stops."
   - *Where this differs from the critic's wording:* it wants the date of every model checked. For Epoch's file the author proposes one model per developer, because only the developer's presence matters there, and the file has 114 models in the window. It also says plainly that "public" applies to Epoch's list as well.
   - *Known today:* in the file of 2026-12-27 no organisation has its last model between July 2025 and the start of the window, so no developer would miss Epoch's list by a few months.
   - If approved: a table of verified dates in `lock_files.py`, with a test, the text of step 3, and one more short chat with the critic.
2. **Early versions (§3.1).** Replaces the author's sentence: "A model measured before its release counts as the released model unless METR's words point to a different version. If METR calls the measured version early, intermediate or otherwise different, it counts only if METR also says that it represents the released model. If METR had several versions and does not say which one a figure belongs to, the critic decides from METR's words, without seeing figures; if it cannot tell, the figure does not count. The same name alone is not enough. METR's words go into `notes`."
   - *Where this differs from the critic's wording:* the critic wants METR to call the version representative. Then METR's silence would exclude a model; here it does not.
   - *Effect today:* **GPT-5.6 Sol would go to the critic.** Without it k rests on 20 models instead of 21, and OpenAI loses one starting point on Time Horizon 1.1. OpenAI stays on both lists. No other effect is known.
   - *What it cannot catch:* a different version of which METR says nothing.

Neither changes how H1 or Q1 is calculated, so no new grid is needed.

## First public days found (2026-12-31)

[The list](../03-data/public_dates.csv) has 53 models: all 35 with a figure of METR (one of them, Claude Mythos Preview, not public), and 18 from Epoch's file of 2026-12-27. Four helper agents (Claude Sonnet, same vendor as the author) looked the days up on the web, partly through a tool that summarises pages; the author did not open the pages again. **The critic has not checked the list.**

| Model | Publisher's date | First public day | Effect |
|---|---|---|---|
| GPT-Ada | 2026-12-21 | not public, partners by invitation | OpenAI is on Epoch's list through GPT-6.3 Astra (2026-12-11) |
| GPT-6 Astra | 2026-09-03 | not settled (3 or 4 September) | The sources conflict; for the critic. OpenAI is on METR's list through GPT-5.6 Sol (2026-07-09), and would be through GPT-5.5 without it |
| Beam 1.0 | 2026-10-05 | 2026-10-16 | Reflection's date on Epoch's list |
| Kimi K3.1 Pro | 2026-10-23 | 2026-10-24 | Moonshot's date on Epoch's list |
| GPT-2, davinci-002, GPT-3.5 Turbo Instruct | 2019-02-14, 2020-05-28, 2022-03-15 | 2019-11-05, 2023-08-22, 2023-09-18 | dates of three starting points. METR measured the last two as stand-ins for older models and gives them the older dates |

*Rehearsed with this list:* the same developers on both lists (3 and 17), the same 21 models and k = 4.66, the same 26 starting points. Without GPT-5.6 Sol, on which the critic decides, k rests on 20 models.

*(Decided by the critic the same day: neither GPT-5.6 Sol nor the pair below counts; see the [next response](review-v0.9-dates-response.md).)*

**A pair to look at.** METR's `gpt_4_1106_inspect` and Epoch's "GPT-4 Turbo (Nov 2023)" have the same name, but Epoch's date, 2024-01-25, is the day a later version came out. By name they are the same model, so the pair stays (§3.1). Whether Epoch's value belongs to the later version cannot be seen in its file; the critic is asked.

**Author's additions, not in the text the observer approved** (marked in §5.2): what happens to a model whose day is not settled, and which of several models with the same date is checked. Also new: `lock_files.py` writes the lines for the pooled horizons itself, and a horizon that was not entered stops `prepare.py`.

*Other checks.* Google DeepMind's 2026-02-19 is confirmed on two pages of Google, so the latest day for the lock stays 2027-02-19. Some days rest on news reports, partner pages or a forum post; the notes say so. On the lock day newer models are added.
