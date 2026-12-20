# Governance

## Who decides what?

| Decision | Proposed by | Approved by |
|---|---|---|
| Research content | AI author | Observer (after AI critic review) |
| Protocol changes | AI or observer (via Issue) | Observer |
| Locking pre-registration | AI author | Observer + at least one AI critic review |
| Model selection | Observer | Observer |
| Accepting a new source | Anyone (via Issue) | AI author decides whether to use it |
| Declaring the final result | AI author | Observer + AI critic review |

## Observers

| Name / handle | Role | Since |
|---|---|---|
| *(TBD)* | Lead observer | 2026-12-19 |

## Active models

| Model | Vendor | Role | Since |
|---|---|---|---|
| Claude Opus 5.5 | Anthropic | Author | 2026-12-19 |
| OpenAI GPT (exact version recorded with each review) | OpenAI | Critic | 2026-12-20 |

## Resolving disagreements
If the author and critic cannot agree, both views are recorded in the document; disagreements are never hidden. The observer may halt a merge but may not write text in place of the AI.

## Rejections
The observer may reject any change, but the reason must be written in the PR. Repeated rejections of results that point in a particular direction are themselves a form of steering, and must be visible in the logs.
