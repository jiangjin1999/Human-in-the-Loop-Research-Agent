# Answer voting · Plan v2

[Survey](../3-paper/paper-survey/README.md) · [Discussion](reviews/2026-07-01__idea.md) · [Progress](progress.md) · [Decisions](milestones.md)

**Approved July 2 for the same 20 questions.** The researcher wants to know how often voting corrects a mistake and how often it spoils a correct answer. This fictional pilot tests a known approach locally.

## Experimental setting

**S1 · Check the comparison.** Compare five votes to one label on the same 20 questions. Before scoring, check whether every row gives an unambiguous winner. Q13 exposed an undefined case. The key stayed closed.

**S2 · Confirmed for these 20 questions.** Keep the questions, one baseline, five votes and denominator. Score unanswered votes as incorrect and count them separately. The [researcher approved this setting with the method](reviews/2026-07-02__split-vote.md#confirm-the-main-experiment). Reuse all original labels. No S1 scores exist to combine with S2. Keep the four method checks separate.

## Method selection

**Fixed** · Same 20 questions, five votes, one baseline and equal weight for each vote.

**Initially open** · How should we handle a split? After Q13 exposed the gap, the researcher approved [only a four-list test](reviews/2026-07-02__split-vote.md#confirm-one-small-test). It changed vote order while keeping counts fixed. The earliest tied leader changed, so the researcher selected the three-vote rule and then approved the main comparison. No exploratory rows enter the main counts.

## Two routes from the same votes

- **R1** would choose the earliest tied leader and score the winner. Swapping the order changed the answer (M1), so this route stopped before scoring.
- **R2** requires three votes. Reuse the same order test (M2), score all pairs (M3), then reconcile the unanswered row within that count (M4). Follow the [tree](overview.html) to see how each step uses the evidence.

## Confirmed method

Pair one baseline label with five separately supplied labels per question. Require at least three votes for the same label. Without a majority, mark the vote unanswered and score it as incorrect. Retain that question and count abstentions separately. Compare both outputs with the same answer key by exact match.

## Main experiment

Use [20 fixed synthetic rows](../0-projects/2026-07-02__pilot/answers.csv). Count both correct, single only, vote only and both incorrect. A positive difference means more questions were corrected than spoiled in this set. Report both counts even if the difference is zero. Count the answers required by each method. This exercise makes no estimate of price, time or performance on other questions.

| Step | Check and deliverable | What waits |
| --- | --- | --- |
| 1. Validate inputs | 20 unique IDs, each with one baseline and five votes. Keep the key closed. | Scoring waits for complete rows |
| 2. Check voting without the key | Every vote has a defined outcome. Show a split and a clear winner. | If the rule is incomplete, ask the researcher before scoring |
| 3. Score the pairs | Open the [key](../0-projects/2026-07-02__pilot/key.csv), match all 20 IDs once and check that the four cells cover all 20. Gains minus losses reconcile the two totals. Report abstentions. | Hold conclusions until the arithmetic checks out |
| 4. Review results | Show all changed rows. Ask if the comparison answers the agreed question. | Initial validation waits for the researcher's review |

## Changes and scope

[Plan v1](reviews/2026-07-01__idea.md#plan-v1) assumed a winner. The [July 2 decision](reviews/2026-07-02__split-vote.md#confirm-the-main-experiment) changed only the rule for scoring votes. Step 2 resumes using the same answers. Documentation may continue during review. All notices are drafts only. No larger run is authorized.

**Current state** · The [review](reviews/2026-07-03__pilot.md) closed initial validation for these 20 questions.
