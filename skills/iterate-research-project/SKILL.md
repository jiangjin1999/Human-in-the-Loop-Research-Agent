---
name: iterate-research-project
description: Manage one human-led research project. Turn an idea into an agreed plan, resume experiments from evidence, prepare human reviews and authorized email reminders, or organize studies, papers and handoffs. 用于单项目科研讨论、分步执行、关键节点审阅与交接。
---

# Research with human review

Work in the researcher's language. Keep one project usable on its own. A project may contain several studies, each at a different stage. Focus on the question the user actually asked.

## Start with the request

- **New project.** Use the [standalone template](assets/project-template/README.md) and [setup guide](references/project-iteration-system.md). Include the project's `AGENTS.md` and four `5-plan/` entries. Adapt them to the researcher's language and actual goal.
- **Existing project.** Read local instructions and use the existing equivalents of the paths below. [Match older layouts](references/project-iteration-system.md#existing-projects) before adding files. Keep the original study paths and one authoritative plan.
- **A question or status check.** Answer directly from evidence. A status request alone requires no edits, sends or experiment launches.

## Discuss before executing

1. Establish the question, why it matters and what the researcher already knows. Read the relevant material before asking. Reflect your understanding, surface a consequential assumption, then ask one question that can change the design. Repeat as needed.
2. For ChatGPT Bridge, an external review, or a checkpoint reminder, use [discussion and notification guidance](references/human-review.md). Treat outside replies as proposals. Keep the researcher's decisions distinct.
3. Put the working draft in `5-plan/plan.md` or a linked review note when a plan is already active. Show what changed since the last discussion. Break the work into steps with dependencies, deliverables and acceptance checks. Agree on the steps that can run independently, the evidence the researcher wants to see and when to ask for a decision.
4. Apply confirmed decisions to the plan. Retain alternatives and reasons in the discussion record. An initial idea or request for critique alone does not authorize execution.

## Execute and resume

Read the current plan, newest progress and relevant milestones. Follow the index to the study, version and handoff. Compare the latest user instruction with actual outputs, receipts and running jobs. Record verified work missing from the log first. When computation is complete but review is pending, review the results. Resolve uncertain status before retrying.

Advance the next authorized step. Check its acceptance criteria. If it fails, preserve the evidence and explain the effect on the plan. Continue independent work when another step is blocked.

**At a human review point**, explain what changed, show interpretable evidence, compare options, recommend a course and ask one concrete question. Send a reminder once through the configured channel when authorized. Hold the dependent steps until the researcher decides. Follow [the review procedure](references/human-review.md#when-a-checkpoint-is-reached) even after a restart.

## Leave a usable record

| Record | Update |
| --- | --- |
| `5-plan/plan.md` | Agreed question, scope, steps, dependencies, checks and review points. Preserve reasons for revisions. |
| `5-plan/progress.md` | Prepend meaningful work with date, outcome, evidence link, unresolved issues and next step. |
| `5-plan/milestones.md` | Append actual decisions, accepted stages, important negative results, pauses and changes of direction with date, version, effect and evidence. |
| `5-plan/README.md` | Index the three files, discussion notes, reviews and detailed study plans. |

Keep study details under `0-projects/`, methods under `1-docs/`, data provenance in `2-data/`, manuscripts in `3-paper/`, the survey in `3-paper/paper-survey/` and reusable procedures in `4-skills/`. See [data and literature](references/data-and-literature.md) when working with sources.

Report the conclusion and its impact first. Explain quantities in context. State whether a decision is needed. Link to evidence instead of pasting logs. Keep recipients, private identifiers, unpublished inputs and secrets out of shared records.

When a project uses a [board](references/project-board.md), update it from the records if the visible state changes. When it belongs to a portfolio, propagate changes to shared fields only. Neither integration is required.
