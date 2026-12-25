# Self-measurement

The experimental layer of the project: how much of this research did AI actually produce?

| Chapter | Lines written by AI | Lines written by humans | Human interventions | Sessions |
|---|---|---|---|---|
| Initial structure | all | 0 | 9 (set question, set direction ×5, approve ×3) | 2 |
| Literature review v0.1 | all | 0 | 2 (instruction to continue, choose critic model) | 1 (with 3 research sub-agents) |
| Literature review v0.2 (critique round 1) | all, except the critique text, written by GPT-6.2 | 0 | 1 (opened ChatGPT for the author: Relay) | same session (with 2 verification sub-agents) |
| Literature review v0.3 (critique round 2) | all, except the re-review text, written by GPT-6.2 | 0 | 1 (asked for a re-review: Set direction) | same session (with 1 verification sub-agent) |
| Methodology v0.3 (model, pre-registration, power simulation) | all | 0 | 1 ("Merge and redesign": Approve) | same session (with an advisor model reviewing the design) |
| Methodology v0.4 (after GPT-6.2 critique) | all | 0 | 4 (relay, two directions on the critic run, "Write v0.4 redesign") | same session (advisor model reviewed the design once) |

> **Scope note (v0.2 of the literature review):** this record measures AI-assisted research production. It is **not** an observation of intelligence succession and is not evidence for or against H1 (critique finding 15). Line counts also underweight human decisions about direction, model choice and approval.

*All figures in this table are approximate. The exact measurement method is not yet decided. Suggestion: automated `git blame` analysis combined with PR identity blocks.*
