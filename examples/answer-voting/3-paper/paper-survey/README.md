# Has voting already been studied?

**Yes.** Sampling several answers and selecting a consistent answer is an established approach. Our [fictional discussion](../../5-plan/reviews/2026-07-01__idea.md) narrows the question to a local check of gains and regressions under a five-answer limit.

## What we checked

The public references were checked on 2026-12-19 while preparing the example. The dates in the fictional project timeline are illustrative. We looked for previous work in the repository and searched the web for “majority vote”, “self-consistency”, “reasoning”, “individual question” and “regression”. The two original abstracts establish close overlap. This small search cannot establish novelty or settle every earlier paper's handling of ties.

| Source | What overlaps | What remains for this project |
| --- | --- | --- |
| [Wang et al., Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) | Compare greedy decoding with selecting a consistent answer across several reasoning paths. | How many answers change in each direction on our fixed set of 20? |
| [Chen et al., Universal Self-Consistency for Large Language Model Generation](https://arxiv.org/abs/2311.17311) | Use a model to select among responses, including free-form text. | Our answers are discrete labels, so a vote can be checked directly. |
| Repository example · reasoning-baselines, study dated July 4 | A separate teaching example plans a comparison of accuracy and sample count. | A design alone supplies no paired outcomes for these questions. |

## Researcher's decision in the example

Keep the question as a local diagnostic. We want to see whether gains hide newly introduced mistakes. We make no claim of a new voting method or a general benefit. [Plan and scope](../../5-plan/plan.md)
