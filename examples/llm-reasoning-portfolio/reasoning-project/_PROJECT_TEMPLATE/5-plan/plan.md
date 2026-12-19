# Research plan

[Discussions](README.md) · [Prior work](../3-paper/paper-survey/README.md) · [Progress](progress.md) · [Decisions](milestones.md)

**Stage 1 · Question under discussion** · **Plan v1 · Draft**

## 1. Research question

What would we learn, and why does it matter? Summarize the closest existing work, the remaining difference or purpose of a replication, and the researcher's decision. Link the survey and discussion. Keep open questions separate.

## 2. Plan for this round

**Already agreed** · What can we rely on?

**Still open** · Which decisions would change the approach?

**Ready to approve** · What can we learn in this round and where do we stop?

### Method

Explain the proposed mechanism, assumptions and constraints. Describe the inputs, operations, expected outputs and how to recognize a mistake before it affects the comparison. Specify when any withheld labels or outcomes may be opened.

### Choosing between methods, if needed

Focus on one uncertain part. Skip this section when the method is clear.

| Candidate and assumption | Prediction on the same small test | What would rule it out or keep it in play? |
| --- | --- | --- |

What is the cheapest case where the predictions differ? What stays fixed? Set a budget, a stop condition and the evidence to show. If the result is inconclusive, what stays open? Who decides what follows?

After the test, link the evidence and record what changed, which alternatives remain and the next authorized step. Keep these observations separate from the main results.

### Main experiments

Outline these while methods are open. Settle the relevant row before running it.

| Claim to test | Data and scope | Comparison and controls | Metric and decision rule | Evidence required for a valid test |
| --- | --- | --- | --- | --- |

Specify the denominator and how to handle missing or ambiguous outcomes. What result would support the claim? What would count against it?

### Execution and review

| Step and dependency | Deliverable | Check against the method | Action on failure | May proceed independently? |
| --- | --- | --- | --- | --- |

For each human review point, name the trigger, the evidence to show, one decision, the work that waits and the agreed reminder. Keep private recipients outside this document.

**Confirmation** · Record the date, version, authorized scope and link to the researcher's decision. Say whether this covers a small test, a conditional next step or the main comparison. A draft leaves execution pending.

## 3. Main results and initial validation

Link the verified implementation, main results and required reviews. Which checks passed? Which targets were missed? State the conclusion and limits separately from execution status.

## Next step and revisions

Give the next authorized action or the decision that blocks it. If the design fails, return to stage 2. Link a proposed revision from the discussion index. Preserve the previous choice, its evidence, the reason for change and the first affected step. Record confirmation before resuming under the new version.
