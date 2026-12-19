# Project Board (PROJECT_BOARD.html)

For the single-project path from question to plan to experiment, use the [research overview](research-overview.md). Use this reference only for a requested or existing project board. Follow the project's equivalent paths. Show current state and links to evidence. Keep private review notes and mail status off public boards.

## 1. Purpose

The board should help a collaborator answer:

- What is this project?
- What is current, blocked, recently changed, and next?
- Which files hold the evidence?
- Which attempts exist under `0-projects/`?
- What data/material boundaries matter?
- Which references support the work?

Keep detailed logs, private records, absolute paths and manuscript text out of this view.

## 2. Source Files (board is downstream of markdown)

Update these first, then sync the board.

| Source | Board use |
| --- | --- |
| `README.md` | name, description, owner, status, priority, current focus, public boundary |
| `5-plan/README.md` | plan navigation and approved review summaries |
| `5-plan/plan.md` | current phase, blockers, next action |
| `5-plan/milestones.md` | confirmed decisions, stage outcomes and changes of direction |
| `5-plan/progress.md` | recent meaningful sync and evidence of change |
| `1-docs/README.md` | Docs topic index and recently updated docs |
| project file tree | public-safe first/second-level structure tree |
| `0-projects/<attempt>/` | attempt cards / collapsed detail blocks |
| `2-data/DATA.md` | source, version, access class, QC, allowed use |
| `3-paper/paper-survey/README.md` | papers, external methods, evidence state |
| `PROJECT_GUIDELINES.md` | behavior rules, classification rules, sync boundaries |

If a source file does not exist, write `TBD` or "not yet formed" instead of inventing content.

## 3. Two Board Tiers

- **Optional starter board.** a navigation map with three parts — entry cards (`README.md`, `AGENTS.md`, `5-plan/plan.md`), the six numbered folder cards including the full paper area and plan, and the recommended iteration loop. Use this tier only when a board is wanted.
- **Current-state board.** adds the top snapshot and the five views below. Promote to this tier once the project has real status, attempts, and evidence to show.

## 4. Information Architecture (current-state board)

Compact top nav or a narrow left nav, with a persistent top snapshot and mutually exclusive views.

| View | Show | Avoid |
| --- | --- | --- |
| Top snapshot | name, one-sentence description, status, owner, recent sync, current focus, one short progress line | phase lists, long plans, attempt lists, methodology |
| Progress | project-level major changes: goal, scope, phase, key output, judgment, public state | daily commands, tiny discoveries, raw logs |
| Docs Map | `1-docs` topic index + first/second-level structure tree with `<details>/<summary>` | full deep tree, private filenames, absolute paths |
| Attempts | mainline attempt blocks first; parked and archived attempts in separate collapsed lanes | mixing every idea into the active path, attempts with no record, messy transcripts |
| Data | source, version, access class, QC, allowed use, public/private boundary | row-level examples, private samples, unapproved paths |
| References | papers, external sources, method references, evidence status, project impact | vague inspirations without evidence |

Do not create a standalone "next step" view. A next step belongs in the top snapshot, `5-plan/plan.md`, Progress, or a specific attempt.

## 5. Layout Rules

- Put a persistent home/back link first, in the upper-left brand area. Inside a portfolio, make it a `Back to dashboard` link pointing to the actual dashboard location; standalone, omit it or point it to the project's own `README.md`. Keep whatever you choose when creating, copying, publishing, or updating the page.
- Keep the first viewport utilitarian: this is a research workbench, not a marketing page. Quiet palette (light background, white cards, one accent color), clear status labels, shallow cards.
- Mobile readable: no horizontal overflow, stacked cards, tappable nav.
- Use collapsed `<details>` for attempts and the structure tree. A closed attempt shows name, status, recent sync, and a one-line conclusion.
- Show a visible page version or recent-sync string, e.g. `YYYY-MM-DD-vN`.
- If you use mutually exclusive views, switch them reliably: a `showView()` that toggles an `active` class **and** sets `hidden`/`aria-hidden` on inactive sections, plus a CSS rule that hides every non-active `.view-section`. Verify that no other view's sections stay visible.

## 6. Docs Map structure tree

`Docs Map` must include both the `1-docs` topic index and a project structure tree that shows at least root-level files/folders and second-level contents. Use relative names only; use `<details>/<summary>` for the second level; never include private-data filenames, sample identifiers, sensitive result names, or absolute paths. Say "expand further as needed" instead of deep-nesting outputs.

## 7. Attempt sync

`Attempts` is driven by `0-projects/<attempt>/`. When an attempt is created or reaches a stable phase or decision point, follow these steps.

1. update the attempt's own README first;
2. update `5-plan/progress.md`, `5-plan/milestones.md`, or `5-plan/plan.md` as needed;
3. sync the collapsed attempt block in the board if Sync Scale Level 2 is reached.

Keep three lanes:

- **Mainline:** active attempts, shown first.
- **Parked:** future attempt ideas, shown only if concrete enough to have a record; otherwise leave them in `5-plan/plan.md` or `0-projects/_parking-lot.md`.
- **Archived:** abandoned/deprecated/superseded attempts, shown collapsed with stop reason and replacement if any. Use `0-projects/_archive/` when moving archived attempt folders.

The board should make the active path obvious. Parked and archived lanes are for recall and audit, not for driving today's work.

## 8. Public-safe copy

If the project has a shareable copy, keep a separate public path (for example `public/projects/<slug>/index.html`). Copy only reviewed HTML and required static assets. Never expose markdown, scripts, logs, caches, raw or derived data, or private files. Remove or replace local absolute paths. If the copy is published under a portfolio dashboard, keep the back link pointing at that deployed dashboard root; if it is published on its own, point the link at the project's public landing page or drop it.

## 9. QA checklist

Before handoff:

- board status matches `README.md` and `5-plan/plan.md`;
- recent sync matches `5-plan/progress.md`;
- Docs Map matches `1-docs/README.md`;
- Attempts map to real `0-projects/<attempt>/` folders;
- Data statements match the `2-data` card;
- References come from `3-paper/paper-survey`;
- no private data, credentials, private filenames, or absolute paths are present;
- page version / recent sync is updated;
- if mutually exclusive views are used, each nav item shows only its own view.
