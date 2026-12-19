# Portfolio Folder And Record System

Read this when creating or reorganizing portfolio folders, deciding where a record belongs, defining the registry, setting up the copyable project template, or writing cross-project handoffs.

## Core Ideas

- Separate overview, data, projects, and AI context into four prefixed top-level areas.
- Keep raw/authoritative data separate from project discussion and from project-derived data.
- Give every durable artifact one narrow home.
- Prefer lightweight Markdown first; add JSON, HTML, scripts, or external tools only when the team needs them.
- Record failed paths and branch decisions, not only success.

## Top-Level Areas

Prefix every area with a short portfolio slug `<slug>` (the demo uses `reasoning`).

| Path | Role | Typical content |
| --- | --- | --- |
| `<slug>-overview` | Team operating entry | overview README, `PROJECT_DASHBOARD.html`, dashboard requirements, project template index, global skills, `public-dashboard/` |
| `<slug>-project` | Concrete research projects | one folder per project or workflow, plus a copyable `_PROJECT_TEMPLATE` |
| `<slug>-data` | Data governance area | raw/authoritative dataset descriptions, manifests, dictionaries, access boundaries, governance notes |
| `<slug>-ai` | Cross-project AI context | handoffs, global prompt notes, context that should survive one conversation, named `<date>_<topic>.md` |

Two root files sit above the areas: `PROJECT_GUIDELINES.md` (global operating rules) and `GIT_WORKFLOW.md` (git identity + commit policy). These are files, not folders, and are not counted as folder cards on the dashboard.

## Project Registry

Use the existing authoritative registry or create `<slug>-project/README.md` and link to it from the overview. Separate three lanes so the mainline stays readable:

| Lane | Purpose | Default dashboard behavior |
| --- | --- | --- |
| Mainline | active or formally preparing projects | visible in the default Project Board |
| Parked | future project ideas, possible directions, plans not ready for execution | `_PROJECT_PARKING_LOT.md` or secondary/collapsed note; not counted as active work |
| Archived | abandoned, deprecated, superseded, or explicitly stopped projects | `_PROJECT_ARCHIVE.md` or `_archive/`; kept for history and reactivation logic |

Use a compact mainline table:

| Field | Meaning |
| --- | --- |
| Project | directory or short name |
| Goal | the question or deliverable it owns |
| Priority | `TBD`, `low`, `medium`, `high` |
| Owner | accountable person or `TBD` |
| Status | `proposed`, `planning`, `preparing`, `active`, `blocked`, `paused`, `done`, `archived` |
| Next action | one concrete next step |
| Blocker | data, method, compute, review, decision, or `none` |
| Evidence | key file, report, run log, review, paper note, or user confirmation |
| Last sync | date of latest meaningful update |

Status must have evidence. Never mark work `done` from memory alone.

Parked future plans need only: idea, why it matters, trigger to revisit, possible owner, source/evidence, and promotion condition. Put them in `<slug>-overview/_PROJECT_PARKING_LOT.md` by default. Do not create a full project folder or dashboard card until the idea has a concrete next action or coordination need.

Archived/deprecated projects need: stop reason, date, superseded-by/replacement if any, last evidence, what not to repeat, and reactivation condition. Record them in `<slug>-overview/_PROJECT_ARCHIVE.md`; if files must move, use `<slug>-project/_archive/<project-name>/`. Keep the folder and evidence; hide it from the default mainline flow unless explicitly reviewing history.

## Challenge Register

Use `<slug>-overview/_CHALLENGE_REGISTER.md` for portfolio-level operational challenges that should be visible but should not become active projects automatically.

Common challenge types:

- **sync drift:** registry, board, project page, or public copy disagree;
- **stale public copy:** published files still show removed, renamed, or outdated work;
- **dirty worktree:** many unrelated changes make ownership and commit boundaries unclear;
- **data-provenance gap:** data status, permissions, versions, or QC notes changed without matching project decisions;
- **local-rule drift:** project-local guidelines, prompts, or skills diverge from the shared template without a recorded reason;
- **handoff backlog:** many handoff or audit notes exist but are not promoted into tasks, docs, registry fields, or archive decisions;
- **archive residue:** deprecated work still appears in default dashboards, docs maps, or public pages.

Use this compact schema:

| Field | Meaning |
| --- | --- |
| Challenge | short public-safe name |
| Type | one of the challenge types above, or `other` |
| Evidence | public-safe relative path, aggregate count, or high-level observation |
| Blast radius | portfolio, one project, one board, data area, public copy, or local rules |
| Owner | accountable person or `TBD` |
| Next action | one concrete review/fix/ask |
| Safety boundary | what must not be exposed or changed without confirmation |
| Sync level | 1, 2, or 3 |
| Last reviewed | date |

Do not store private project names, raw data names, local absolute paths, person names, or sensitive details in public examples. A challenge record is not a repair plan; create a project-level note or concrete `0-Project/<date>_repair-.../` attempt only when there is an executable fix.

## Project setup

1. For a proposed idea, check whether the researcher wants an active project or a parked note. Reuse existing project paths when registering work.
2. For a new project, start from the portfolio's own `_PROJECT_TEMPLATE/` or the standalone skill template if installed. With neither available, create a README, AGENTS.md and folders for studies, documents, data notes, papers, local skills and plans. Use `0-projects/`, `1-docs/`, `2-data/`, `3-paper/paper-survey/`, `4-skills/` and `5-plan/` for a new layout.
3. Give the project an actual question. In `5-plan/`, link the plan, newest-first progress, chronological decisions, reviews and study handoffs from `README.md`. Record steps, acceptance checks and human review points in `plan.md`. Use `progress.md` and `milestones.md` for actual events. Keep existing equivalents where appropriate. A plan discussion does not authorize a run.
4. In `AGENTS.md` describe how to resume from evidence and communicate with the researcher. Lead with the conclusion, explain each decision and link the evidence. At a requested review point, ask one concrete question, hold dependent work and follow the agreed notification policy.
5. Add a registry link and the appropriate dashboard card if used. Keep boards and any public pages separate. Check links, authorship and Git safety before a requested commit.

## Data Safety Records

For any project or dataset, record: source and location; public/private sensitivity; whether data can be copied, exported, or published; version/date; key fields or dictionary location; QC or known quality issues; de-identification requirements; and where scripts and outputs may live. Keep project-derived data (processed features, trajectories, analysis-ready tables, QC intermediates, project dictionaries) under the project's data area; keep the global `<slug>-data` area for raw/authoritative datasets, inventory, access boundaries, and governance. Never store row-level private examples in overview, skill, or handoff files.

## Cross-Project Handoff

Use `<slug>-ai/<date>_<topic>.md` for portfolio-level context that should survive a thread, context compression, or a switch to another project: current portfolio state in a few bullets, changed sources of truth, open decisions and who should decide, stale assumptions to re-check, and the next recommended action. Keep command logs in project-local `progress.md`, not in handoffs.

If the context belongs to one project, use the project-local rule instead: project discussion goes to `1-Docs/<date>_<topic>.md`, attempt-level notes go to `0-Project/<attempt>/docs/<date>_<topic>.md`, and status/next/action continuity goes to the project plan and progress file.
