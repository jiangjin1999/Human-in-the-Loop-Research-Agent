# Answer voting pilot

The [20 invented rows](answers.csv) contain a single answer and five separate votes per question. No model was called. The vote columns are in draw order. Each label is A, B or C.

## Check the rule before scoring

Q01 has three A votes, so A wins. Q13 has two A, two B and one C. The [original plan](../../5-plan/reviews/2026-07-01__idea.md#plan-v1) left that case unresolved. The [four-list check](../../5-plan/reviews/2026-07-02__split-vote.md#compare-the-candidates) tested order effects separately, without seeing the key. After the [v2 decision](../../5-plan/reviews/2026-07-02__split-vote.md), Q13 is unanswered and scores zero. It stays in the denominator. All other questions have a majority.

## Reconstruct the results

Once the rule is agreed, compare each method with the [key](key.csv) and total the [four cells](counts.csv).

| Single answer | Vote correct | Vote incorrect or unanswered | Total |
| --- | ---: | ---: | ---: |
| Correct | 12 | 2 | 14 |
| Incorrect | 3 | 3 | 6 |
| Total | 15 | 5 | 20 |

| Question | Key | Single answer | Vote | Change |
| --- | --- | --- | --- | --- |
| Q13 | A | A | Unanswered | Lost |
| Q14 | C | C | B | Lost |
| Q15 | B | A | B | Gained |
| Q16 | A | C | A | Gained |
| Q17 | C | B | C | Gained |

Three gains minus two losses give one more correct answer, or five percentage points on these 20 questions. The vote uses 100 labels versus 20 for the baseline. We can identify changes, but the labels alone cannot explain why they occurred.

[Review](../../5-plan/reviews/2026-07-03__pilot.md) · [Plan](../../5-plan/plan.md)
