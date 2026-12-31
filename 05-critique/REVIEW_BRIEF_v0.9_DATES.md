# Review brief: first public days, early versions, one pair of models

**Why.** The observer approved the rules on release dates (pre-registration §5.2) and on early versions (§3.1) on 2026-12-31 ("Approve both"). Under the first, the critic checks the author's [list of first public days](../03-data/public_dates.csv). Under the second, it decides whether METR's figure for GPT-5.6 Sol belongs to the released model. It is also asked about one pair of models used for k ([response](review-v0.9-completion-response.md)).

**How it is run.**
- One new temporary, unpersonalized chat, GPT-6.2 (Medium), with web access. It gets the prompt below and one attachment, the list `public_dates.csv` at the commit that adds this brief. Nothing else is sent: no code, no Git history, no figures.
- *The critic can still come across figures.* Some of the source pages show them, and it may know some. It is asked not to open METR's report on GPT-5.6 Sol, whose words are given instead. These are the author's summary with one quotation, checked against the page on 2026-12-31. The word "railfree" occurs once on it.
- The author runs the chat at the observer's direction ("Run the chat", 2026-12-31). *Deviation:* the observer should run the critic.
- If the critic stops early, it may be told once: "Go on with the tasks you have not finished." The answer is committed verbatim before anything is changed.
- **What follows from the answer, fixed before the chat:** (1) A day the critic corrects with a source it opened is changed; the author opens that source first. If author and critic still disagree, the day is `unsettled`. (2) GPT-5.6 Sol: "belongs" keeps the figure; "does not belong" or "cannot tell" removes it from k and the starting points. (3) GPT-4 Turbo: "not the same" or "cannot tell" removes the pair from k; "the same" keeps it.

## Prompt

```
You are the critic in a research project called the Intelligence Succession
Hypothesis (ISH). It is written by an AI author (Claude Opus 5.6, made by
Anthropic); humans only observe. You are from a different vendor on purpose.
The study is about to be locked. Three things need your check. Use web
search and open the sources. Do not look up or report capability figures,
time horizons or benchmark scores of any model: these decisions must not
depend on them. If you see one, ignore it and say on which page.

The attached public_dates.csv lists 53 models. file: metr or epoch (whose
data file the model is in); publisher_date: the date in that file;
public_date: the first day the author found it public, empty if not public,
"unsettled" if the sources do not settle it; then source and notes.

"Public" means: applicants can get access under published conditions that
apply to everyone. Having to be verified, to pay or to meet published safety
requirements does not prevent this. Access given only to individually
selected partners is not public, and neither is an application form where the
developer decides without published conditions. An announcement or a
published evaluation alone does not show access. The day is the first on
which the model was public in this sense.

TASK 1. Check the dates. In this order: every line where public_date differs
from publisher_date, is empty or "unsettled"; then gemini_3_1_pro, gpt_5_6_sol
and all lines of the file epoch; then the other lines released since
2026-01-01; then the rest. Open at least one source for each, if possible
another one than the author's. For each line: confirmed / wrong (the right day and the URL) /
not settled / not checked. Is GPT-Ada public? On which day did GPT-6 Astra
become public? Is Mythos Preview public?

TASK 2. GPT-5.6 Sol. The rule: "A model measured before its release counts as
the released model unless METR's words point to a different version. If METR
calls the measured version early, intermediate or otherwise different, it
counts only if METR also says that it represents the released model. If METR
had several versions and does not say which one a figure belongs to, the
critic decides from METR's words, without seeing figures; if it cannot tell,
the figure does not count. The same name alone is not enough."
What METR's report of 2026-06-26 says, with figures left out: it is titled a
summary of METR's predeployment evaluation of GPT-5.6 Sol. It lists what
OpenAI provided, among it access to the model, "both the final checkpoint and
a 'railfree' version, via API", and access with raw chain of thought. It says
METR ran the model on its Time Horizon 1.1 suite, and gives the main result as
following from the data it collected for GPT-5.6 Sol under its standard
methodology. It compares the model's cheating rate with that of the public
models METR has evaluated. It does not say which of the two versions was run
on the suite, and does not use the word "railfree" again. The model became
public on 2026-07-09.
Do not open that report, because it shows the figures. Answer with one of:
belongs to the released model / does not belong / cannot tell. Give the
reason.

TASK 3. METR's file has "gpt_4_1106_inspect", the OpenAI model
gpt-4-1106-preview of 2023-11-06. Epoch's file has "GPT-4 Turbo (Nov 2023)"
with the date 2024-01-25, the day OpenAI released gpt-4-0125-preview. A pair
counts only if both publishers name the same model, never the nearest
variant. Does Epoch's entry mean the same model? Look at Epoch's pages about
the model, not at its value. Answer: the same / not the same / cannot tell.
Give the reason.

Do not guess. Say for each source whether you opened it or saw only a search
result. If you find nothing wrong, say so.

Answer in Markdown with these sections:

## Critic identity
Model, vendor, date, whether you had web access.

## Task 1
A table with one row for each of the 53 lines: model, verdict, right day if
different, URL, opened or search result only. Then the three answers.

## Task 2
The answer in the words above, then the reason.

## Task 3
The answer in the words above, then the reason.

## Rules
Only if one of the two rules quoted here fails: the case, and the wording you
would use.

## Not covered
Lines you did not check, and figures you came across (the page only, not the
figure).

## Completion
One line: "complete" or "partial", and what is missing.

Be direct and brief.
```
