# Optional example · LLM reasoning portfolio

For [one project](../../../README.md), use the standalone skill. This fictional portfolio adds a registry and overview across three projects. See the [registry](../reasoning-project/README.md) and [folder guide](PROJECT_TEMPLATE.md).

## Preview locally

Run this from the repository root with Python 3. The command serves only the fictional example on the local machine.

```sh
python3 -m http.server 8137 --bind 127.0.0.1 --directory examples/llm-reasoning-portfolio
```

Open the [portfolio dashboard](http://127.0.0.1:8137/reasoning-overview/PROJECT_DASHBOARD.html), the [example project](http://127.0.0.1:8137/reasoning-project/reasoning-baselines/PROJECT_BOARD.html) or the [sanitized public copy](http://127.0.0.1:8137/reasoning-overview/public-dashboard/). The cards display a static sample. No server stores changes or sends messages.

For the optional skill, link `skills/manage-research-portfolio` into the same skill directory used in the [installation instructions](../../../README.md#start). Then ask Codex to use `$manage-research-portfolio` to reconcile the registry with the three project plans.


Contents:

- `PROJECT_DASHBOARD.html` — the portfolio dashboard (control console). Persistent Portfolio Overview plus three views: Project Board, Data Board, Usage Guidelines. This is the human entry to the whole portfolio.
- `PROJECT_DASHBOARD_REQUIREMENTS.md` — the running requirements/spec log for the dashboard. Any change to the dashboard is described here first, then implemented.
- `PROJECT_TEMPLATE.md` — the mapping between the new project template and this portfolio.
- `_PROJECT_PARKING_LOT.md` — future project ideas that should be remembered but not yet promoted into the mainline dashboard.
- `_PROJECT_ARCHIVE.md` — abandoned, deprecated, or superseded projects with stop reason and reactivation condition.
- `_CHALLENGE_REGISTER.md` — portfolio-level drift and operational debt with owner, next action, safety boundary, and sync level.
- `DASHBOARD_DEPLOYMENT.md` — how the dashboard is published (only the public-safe copy is deployed).
- `skills/` — portfolio-level reusable procedures (distinct from any single project's `4-Skills/`).
- `public-dashboard/` — the public-safe static copy that gets deployed. It never contains private data; each project has a sanitized page under `public-dashboard/projects/<slug>/`.

Rules:

- The dashboard shows current state and navigation only, never a full change log.
- Mainline projects appear on the default Project Board; parked and archived projects stay in the underscored secondary files unless intentionally promoted or reviewed.
- Challenges are recorded before repairs; do not turn every drift finding into a broad cleanup task.
- Update the source Markdown and plan first, then the project `PROJECT_BOARD.html`, then this dashboard if portfolio-level fields changed.
- Only public-safe static files are deployed; never publish the whole workspace.
