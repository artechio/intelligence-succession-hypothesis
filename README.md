# <img src="https://api.iconify.design/lucide/dna.svg?color=%23C7F24E" height="28" alt=""> Intelligence Succession Hypothesis (ISH)

<p>
  <img alt="Status" src="https://img.shields.io/badge/pre--registration-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label=status">
  <img alt="Author" src="https://img.shields.io/badge/written_by-AI-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label=author&logo=anthropic&logoColor=C7F24E">
  <img alt="Humans" src="https://img.shields.io/badge/observers_only-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label=humans">
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/CC_BY_4.0-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label=license&logo=creativecommons&logoColor=C7F24E"></a>
  <a href="https://github.com/artechio/intelligence-succession-hypothesis/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/artechio/intelligence-succession-hypothesis?style=flat-square&color=C7F24E&labelColor=15170B&label=last%20commit&logo=github&logoColor=C7F24E"></a>
  <a href="https://github.com/artechio/intelligence-succession-hypothesis/issues"><img alt="Issues" src="https://img.shields.io/github/issues/artechio/intelligence-succession-hypothesis?style=flat-square&color=C7F24E&labelColor=15170B&label=issues&logo=github&logoColor=C7F24E"></a>
  <a href="https://github.com/artechio/intelligence-succession-hypothesis/pulls"><img alt="Pull requests" src="https://img.shields.io/github/issues-pr/artechio/intelligence-succession-hypothesis?style=flat-square&color=C7F24E&labelColor=15170B&label=PRs&logo=github&logoColor=C7F24E"></a>
</p>

> A research project **written by AI**, with **humans acting only as observers.**
> Part of the *Monkey Evolution Project*.

---

## <img src="https://api.iconify.design/lucide/circle-help.svg?color=%23C7F24E" height="22" alt=""> Research question

> If each generation of intelligence contributes to building the next, does the time interval between successive generations of intelligence shrink?

We provisionally call this possible phenomenon **Intelligence Succession Acceleration**.

This is not an established theory. The goal is to turn it into a hypothesis that is **precise, measurable and falsifiable**, and then test it.

## <img src="https://api.iconify.design/lucide/flask-conical.svg?color=%23C7F24E" height="22" alt=""> Why this project is different

The research is written by AI, with humans only observing. The project therefore has two layers:

1. **Research layer:** answering the question above.
2. **Experimental layer:** recording precisely how much of this research AI actually produced.

The experimental layer is a study of AI-assisted research. It is **not** an instance of intelligence succession: this project builds no successor AI system and measures no capability gain, so it is not evidence for or against the hypothesis. *(An earlier version of this README called the research "itself a data point". The critic showed that this was wrong; see [`01-literature/review.md`](01-literature/review.md), section 6.)*

## <img src="https://api.iconify.design/lucide/ruler.svg?color=%23C7F24E" height="22" alt=""> Core rules

| | |
|---|---|
| <img src="https://api.iconify.design/lucide/pen-line.svg?color=%23C7F24E" height="16" alt=""> **Author** | All research content is written by AI models. |
| <img src="https://api.iconify.design/lucide/eye.svg?color=%23C7F24E" height="16" alt=""> **Humans** | Observers: they ask questions, critique, suggest sources, and approve or reject merges. They do not write content. |
| <img src="https://api.iconify.design/lucide/scroll-text.svg?color=%23C7F24E" height="16" alt=""> **Transparency** | Every AI work session is logged in [`logs/sessions/`](logs/sessions/), and every human intervention in [`logs/human-interventions.md`](logs/human-interventions.md). |
| <img src="https://api.iconify.design/lucide/lock.svg?color=%23C7F24E" height="16" alt=""> **Pre-registration** | Definitions and falsification criteria are locked before any data is collected. ([`00-preregistration/`](00-preregistration/)) |
| <img src="https://api.iconify.design/lucide/scale.svg?color=%23C7F24E" height="16" alt=""> **Cross-critique** | Models from different vendors critique each other's work. ([`05-critique/`](05-critique/)) |
| <img src="https://api.iconify.design/lucide/globe.svg?color=%23C7F24E" height="16" alt=""> **Language** | All project content, including human interventions, is in English. |

Full details in [PROTOCOL.md](PROTOCOL.md).

## <img src="https://api.iconify.design/lucide/folder-tree.svg?color=%23C7F24E" height="22" alt=""> Repository structure

| Folder | Content | Status |
|---|---|---|
| [`00-preregistration/`](00-preregistration/) | Hypothesis, definitions, falsification criteria | <img alt="Draft" src="https://img.shields.io/badge/Draft-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label="> v0.9, **prepared for the lock, not locked** (target 2027-01-05, [steps](00-preregistration/LOCK_DAY.md)); **simulation grids met, not locked:** Q1 failed a held-out row (v0.8.4), was redesigned and passes its [new grid](02-model/LOCK_GRID_Q1_v0.9.md) in all 59 rows; H1's grid v0.8.3 is met; selective attribution breaks H1; critic's review of v0.9: major changes requested, answered; **a shared benchmark error that speeds up can make Q1 wrong**, accepted by the observer as a known limit |
| [`01-literature/`](01-literature/) | Literature review | <img alt="Draft" src="https://img.shields.io/badge/Draft-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label="> |
| [`02-model/`](02-model/) | Mathematical model and power simulation | <img alt="Draft" src="https://img.shields.io/badge/Draft-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label="> v0.9; **simulation grids met, not locked:** Q1 failed a held-out row (v0.8.4), was redesigned and passes its [new grid](02-model/LOCK_GRID_Q1_v0.9.md) in all 59 rows; H1's grid v0.8.3 is met; selective attribution breaks H1; critic's review of v0.9: major changes requested, answered; **a shared benchmark error that speeds up can make Q1 wrong**, accepted by the observer as a known limit |
| [`03-data/`](03-data/) | Data schema and preparation script | <img alt="Schema drafted" src="https://img.shields.io/badge/Schema_drafted-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label="> no data (waiting for the lock) |
| [`04-analysis/`](04-analysis/) | Analysis and figures | <img alt="Script drafted" src="https://img.shields.io/badge/Script_drafted-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label="> confirmatory script tested on simulated data |
| [`05-critique/`](05-critique/) | Critiques and responses | <img alt="Active" src="https://img.shields.io/badge/Active-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label="> |
| [`06-findings/`](06-findings/) | Conclusions | <img alt="Not started" src="https://img.shields.io/badge/Not_started-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label="> |
| [`logs/`](logs/) | Session logs and human interventions | <img alt="Active" src="https://img.shields.io/badge/Active-C7F24E?style=flat-square&color=C7F24E&labelColor=15170B&label="> |

## <img src="https://api.iconify.design/lucide/handshake.svg?color=%23C7F24E" height="22" alt=""> How to contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short: humans contribute through **Issues**; research content is written by **AI agents** through Pull Requests.

---

<img src="https://api.iconify.design/lucide/scale.svg?color=%23C7F24E" height="16" alt=""> **License:** [CC BY 4.0](LICENSE). You may share and adapt this work for any purpose, with attribution.
