# Project setup and records

## New projects

The [template](../assets/project-template/README.md) ships with this skill. A new project can start without a portfolio, a website, a Git remote, an email account or an external discussion thread.

1. Check the intended project root and existing contents. For a new directory copy the contents of `assets/project-template/`, including `.gitignore`. For an existing directory follow the compatibility guidance below. Never copy over local rules.
2. Use the template's English `AGENTS.md` or put the [Chinese](../assets/project-template/AGENTS.zh-CN.md) or [Japanese](../assets/project-template/AGENTS.ja.md) version at the new project root as `AGENTS.md`. In a new project, retain just the chosen variant as `AGENTS.md`. Adapt the project text, headings and working agreements to the researcher's language. Keep the filenames stable.
3. Write the actual question in the README. Replace prompts in the plan with known context, previous work, unresolved choices and a useful first step. For an open idea, start with discussion and [check prior work](data-and-literature.md#prior-work) before settling the question. Confirm what the current round can test and where to stop. The method or main comparison can remain open while a small test resolves a choice. Never copy a demonstration's status, dependency, results or approval into a new project.
4. Link the plan, progress and decisions from the README. Set the language, project title and initial question in the plan index. Maintain the [research overview](research-overview.md) from this index. Check that the links resolve from their own documents. If the project uses Git, check identity before making a requested commit and stage explicit safe paths. File organization itself needs no commit or publication.

## Existing projects

Follow local instructions, named current pointers and the files the researcher actually uses. Resolve aliases before counting or moving anything. Preserve path dependencies, archive links and read-only data. Ask about ambiguous authority only when it affects the next action.

| Purpose | New default | Examples of older equivalents |
| --- | --- | --- |
| Studies | `0-projects/` | `0-Project/` with dated attempts |
| Methods | `1-docs/` | `1-Docs/` |
| Data notes | `2-data/DATA.md` | `2-Data/DATA.md` or an existing data registry |
| Paper and survey | `3-paper/paper-survey/` | `3-Paper_Survey/` or `3-paper-survey/` |
| Local procedures | `4-skills/` | `4-Skills/` |
| Plans and handoffs | `5-plan/` | `_ai/task_plan.md`, `_ai/progress.md`, `_ai/findings.md`, `_ai/project_overview.md` or a designated plan elsewhere |

For an existing project, use the equivalent paths in all instructions. Do not introduce a second live plan or progress log. An existing `_ai/` can continue to store findings, an overview and a board specification. If the researcher asks for the new layout, link an existing authoritative plan from the index, or migrate the agreed files, update references, verify links and keep the earlier history. Preserve detailed study-level plans. Merge relevant communication guidance into existing instructions without replacing local requirements.

## Research decisions and records

Use the plan for direction and the study for evidence. If the project already has an approved plan, draft revisions separately under `5-plan/reviews/`. Carry a decision into the active plan only when confirmed. See [human review](human-review.md) for a full discussion and reminder procedure.

| Situation | Where to write |
| --- | --- |
| A plan discussion or checkpoint | `5-plan/reviews/YYYY-MM-DD__topic.md` as needed, linked from `5-plan/README.md` |
| A method comparison, meeting or design note | `1-docs/` and its index, or the relevant study's `docs/` |
| A concrete experiment or audit | `0-projects/YYYY-MM-DD__topic/` |
| A promising but uncommitted idea | A proposed section or `0-projects/_parking-lot.md` with a reason to revisit |
| A superseded study | Mark it archived in place, or use the project's archive convention. Record its final evidence, stop reason, possible replacement and what to avoid repeating. |
| A discrepancy between evidence, instructions and summaries | Record what disagrees, the affected scope, evidence, owner if known, risk and next check. Repair only the agreed scope. |

Keep a study's question, hypothesis, inputs, code and configuration versions, run identity, command, metric, output location, failed paths, limitations, interpretation and next action together. Small studies can use one README. Larger ones can keep a detailed task plan, findings and progress with separate folders for preparation, design, execution, analysis and reviewed materials. Link to shared inputs by version. Keep one copy of restricted data.

A follow-up check can belong to the same study. A distinct question or an independently reproducible comparison deserves a separate record. Keep each run's inputs and results identifiable. Preserve earlier work when an assumption or metric changes.

Include the experimental setting in the study record. Where a setting changes, keep the decision and its impact on previous baselines, scores and comparisons with the plan. See [setting checks](human-review.md#testing-an-experimental-setting).

## Sync levels

| Change | Minimum useful update |
| --- | --- |
| 0 · Read-only question | Answer from evidence. |
| 1 · A study changes | Record results and validation with the study. Summarize meaningful progress in the project log. |
| 2 · Project state changes | Update the relevant plan, decision history or index and refresh the research overview. Keep any existing project board in sync. |
| 3 · A shared field changes | Update the existing portfolio registry and dashboard when relevant. Treat external publication as a separate authorized action. |

Before switching topics, make it possible to continue without the chat. Include the current question, completed step, decision, evidence, unresolved issues and next action in the narrowest useful file.
