# Which voting rules are sensitive to order?

[Plan v1](2026-07-01__idea.md#plan-v1) · [Original votes](../../0-projects/2026-07-02__pilot/answers.csv) · [Plan v2](../plan.md)

**Stage 3 · Pause before scoring.** Q13 has votes A, B, B, C, A. Two labels have two votes each. The plan assumes a winner. We kept all answers, paused scoring and left the answer key closed.

## Confirm one small test

**Back to stage 2.** The researcher wants the order of equally weighted votes to have no effect. Two rules are plausible. Using the earliest tied label guarantees an answer. Requiring three votes can leave a question unanswered. The choice affects scoring.

**Proposed test.** Keep the counts fixed and change only the order. Try one split and one clear majority in two orders each. No new model calls or answer keys. Stop after four invented lists.

| Candidate | Prediction on a split | What would rule it out? |
| --- | --- | --- |
| Choose the first of the tied leaders | The winner may change with order | Different answers for the same counts |
| Require at least three votes | Abstain in both orders | A change with order or failure on the clear majority |

If the rules agree on all four lists, keep both in play. If a clear majority fails, check the implementation first. Either way, return for a decision before scoring the 20 questions.

### Email draft

> **[Review requested] Answer voting · Check order dependence first?**
>
> One question has a split vote. I suggest comparing two rules on four invented lists. Changing only the order can reveal whether a rule changes the answer. May I run just that test? The 20 questions will stay unscored. Please reply in the Answer voting task.

**Notice** · Draft only. No email sent.

**Researcher · July 2, fictional decision** · I approve just this four-list check. I want to see the result before choosing the rule for the main experiment.

## Compare the candidates

**Stage 3.** The [four test lists](../../0-projects/2026-07-02__pilot/order-check.csv) have no answer keys. A blank in the last column means unanswered.

| Case | Votes in order | Earliest tied leader | Three-vote minimum |
| --- | --- | --- | --- |
| Split | A A B B C | A | Unanswered |
| Same counts | B B A A C | B | Unanswered |
| Clear majority | A A A B B | A | A |
| Same counts | B B A A A | A | A |

Both rules pass the clear majority check. Only the first rule changes its answer on the split. This is enough to reject it under the agreed order requirement. We have learned nothing yet about accuracy.

## Confirm the main experiment

**Back to stage 2.** I recommend requiring three votes. It avoids an order-based choice, at the cost of unanswered questions. Keeping them as incorrect preserves the denominator. Shall we use that rule for all 20 questions?

**Researcher · July 2, fictional decision** · Yes, I approve v2 for all 20. Count unanswered questions separately too. Use the original answers.

**Stage 3 · Resume.** Check the rule again on the original votes. Then open the key and score the same 20 questions. Keep the four invented lists out of the main results. Record S1 as superseded. Under S2 the original 20 inputs and baseline still apply. The new rule affects scoring only. [Result review](2026-07-03__pilot.md)
