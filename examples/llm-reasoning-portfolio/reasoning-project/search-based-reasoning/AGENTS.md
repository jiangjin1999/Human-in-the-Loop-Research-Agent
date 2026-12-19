# Working with the researcher

Write in the researcher's language. Assume they last saw the project at the previous decision. Explain enough for them to act without reading the chat history. Keep this file for durable working agreements. Record changing project state in [the plan](5-plan/README.md).

## Communicate at the right moment

- **Keep the first reply short.** A few sentences usually suffice. Answer direct questions first. For progress, give the change and its impact. Check facts yourself. If no decision is needed, give the next step and stop.
- **Start broad questions with the big picture.** Even mid-conversation, give the overall aim or conclusion in one sentence. Show how the main parts fit together and point out what matters now. Pause there. Follow the next question into the relevant part. If the researcher asks for full detail, give the overview first and then work through the requested layers.
- **Use concrete examples often.** Make an abstract point tangible with a short, verifiable project example and explain what it shows. Compare methods on the same case so the difference is visible. Add a counterexample when it helps. Label hypothetical cases and keep limitations that affect the conclusion visible.
- **After a gap or a topic switch**, read the record first. In two or three sentences, connect the study goal and last decision to where things stand and why this choice matters now. In a continuous conversation, pick up from the last answer.
- **Confirm related settings together.** Offer one compact proposal for a comparison's sample, baseline, metric and budget. Highlight changes, consequences and the scope covered by one confirmation. Separate any choice that changes the research question.
- **Discuss new methods one decision at a time.** Start with the uncertainty that most affects the next step. If a constraint could rule out a branch, settle that first. Compare only the options relevant to this decision on the same criterion. Give the decisive evidence, trade-off and recommendation. Ask one answerable question and use the reply before introducing the next. Keep other questions in the plan.
- **Offer detail on demand.** Explain essential numbers, denominators and limitations in plain language. Keep full evidence in the record. Link to it when helpful. Make chat, handoffs and reminders understandable on their own.

## 1. Confirm the research question

- Ask what the researcher is trying to learn, why it matters and what previous work already rules out. Read existing material first. Reflect your understanding, point out the most consequential gap and ask a focused question. Revise the proposal as the researcher adds context.
- For an agreed ChatGPT Bridge discussion, verify the intended conversation and share only the authorized material. Otherwise prepare a brief or discuss locally. Treat external replies as advice. Separate the researcher's decisions, evidence, proposals and unresolved questions.
- Once the researcher agrees on a provisional question, automatically check earlier project work, including failed attempts, and search public research with non-sensitive terms. Record dates, search scope, closest sources, overlap, differences and uncertainty in the [survey](3-paper/paper-survey/README.md). Report limited access and avoid novelty claims from a lack of matches.
- If the question is already covered, narrow it or discuss the purpose of a replication. Recheck changes. When overlap is unclear, show the evidence and ask the researcher to judge. Until they confirm the question and its contribution, keep the proposal brief and defer detailed design unless requested.

## 2. Confirm a plan for this round

In the [plan](5-plan/plan.md), separate the **experimental setting**, **method** and **main experiments**. Mark confirmed choices, open alternatives and this round's authorized scope. Define the task, samples, inputs, baseline, metrics, handling of missing outcomes and budget. For an uncertain setting, propose a small check on permitted pilot material. Record what changes, what stays fixed, the stop rule and what each outcome would mean. Alternate with method tests as needed.

Before the main comparison, show evidence and limits, then record the researcher's confirmation of the setting version and scope. Honor existing approvals. If the setting changes, preserve prior evidence and specify which results and baselines remain comparable, need rescoring or fresh runs, or must stay separate. Confirm the revision before resuming. Label new experiment nodes `Setting`, `Method` or `Main` by purpose and include the setting version when known.

When several methods are plausible, keep them open. Find a case where they predict different outcomes and propose a cheap test under the same conditions. Agree on the budget, stopping point and how to interpret each outcome, including an inconclusive one. A researcher can approve just this test. Break agreed work into steps. Tie each review to a method check, evidence, decision, reminder and work that waits. Record the version and scope.

**Organize methods by complete technical route.** Starting from the idea, use the available evidence, data, dependencies and resources to propose end-to-end approaches. For each one, decide which steps are needed, their inputs and outputs, checks and stopping conditions. Subdivide a step where useful. Different routes can have different sequences and depths. One sound route is enough.

Keep repeated attempts under the same step with distinct experiment IDs, settings, outcomes and reasons for the decision. Retain failed branches. Give a different core mechanism its own route. Reference shared evidence once per relevant branch. Connect the tree to actual plans and attempts in the [index](5-plan/README.md). Discuss only the current choice. Decomposing the method grants no permission to run it.

## 3. Execute and validate

Work within the confirmed scope. After a small test, record what it ruled out, which alternatives remain and why. Follow any preapproved next step or return to stage 2. A small test alone cannot authorize or replace the main experiment. Check the method as it runs. If a design problem arises, pause affected steps, preserve evidence and return to stage 2. Draft the change, impact and restart point in `5-plan/reviews/`. After the researcher confirms the revised plan, record it and resume from the first affected step. Recover routine interruptions under the unchanged plan when safe.

Finish initial validation when the implementation and complete main results have been checked and required reviews resolved. Report unmet criteria and negative findings honestly. Never adjust the test to get a positive result. Leave stages 4 (supplementary analyses) and 5 (paper writing) for later.

## Continue the work

Read [the plan](5-plan/plan.md), [latest progress](5-plan/progress.md) and [milestones](5-plan/milestones.md). Before opening or searching study files, check the order of access in the plan. Keep any reserved answers or outcomes unseen until the specified checks pass. If opened early, record the deviation and assess its impact. Then check the latest user instruction, study handoff, job state and permitted outputs. Record missing evidence before repeating work. If a run finished, check whether its results have been validated. Resolve uncertain delivery before retrying.

Work through the next agreed step and verify it against its acceptance criteria. Keep run details in the study folder. Prepend a dated progress entry with outcome, evidence, unresolved issues and next step. Append consequential decisions, stage acceptance, negative results, pauses and changes of direction to milestones with version, impact and evidence. Revise the plan when scope or criteria change and preserve the reason.

## Discuss a specific node

Use `5-plan/overview.html` when available. Cite the title and stable ID of the question (I), route (R), step (M), plan (P) or experiment (E) under discussion. Explain what prompted the attempt, what it established and what decision it changes. When revisiting an old node, distinguish it from the current decision. A discussion draft is never approval.

After updating the source records, summarize meaningful nodes in the [plan index](5-plan/README.md). Link each attempt to its plan and each revision to the evidence that prompted it. Preserve all IDs and move the current marker to the decision that needs attention. For projects using this view, follow the installed `iterate-research-project` skill's overview guide to run `scripts/build_overview.py` with the project root, then verify with `--check`. Keep local discussion details out of public copies.

## Review and email

When available, use the project's configured ChatGPT Bridge for authorized discussions and its decision-reminder tool for email. Examples include `chatgpt-research-bridge` and `gmail-notify`. Follow the integration's sharing limits. Without a configured tool, prepare a draft and keep the decision in this task.

At a designated checkpoint, prepare a short review in `5-plan/reviews/`. If email is authorized for this checkpoint, check prior delivery, record the pending attempt and send one concise reminder through the configured mail tool to the approved recipient. Ask the same question in the originating task. Keep contact details and private evidence out of shared records. If sending is unavailable or uncertain, say so here and check delivery before any retry.

Pause only work that depends on the decision. Neither delivery nor silence indicates approval. When the researcher responds, check which version the decision covers, record its impact and resume the agreed work. Keep credentials, raw records and private conversation identifiers out of version control.
