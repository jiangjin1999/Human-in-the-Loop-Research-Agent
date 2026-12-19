# Dashboard Deployment

How the portfolio dashboard is published. **Only the public-safe static copy is ever deployed** — never the whole workspace.

## What gets deployed

Deploy only `reasoning-overview/public-dashboard/`:

- `index.html` — the public landing (Project Board cards linking to per-project pages).
- `projects/<slug>/index.html` — one sanitized page per project.
- `_state/dashboard-state.json` — an illustrative snapshot of priority, owner and page version. These static pages have no write service.

Never deploy: review notes, raw data, `5-plan/` or `_ai/` working memory, run logs, pid files, backups, or anything under `reasoning-project/*/2-Data/`.

## Serve locally

```bash
cd reasoning-overview/public-dashboard
./serve.sh 8080   # serves ONLY this folder
```

## Freshness

- The page shows a version `YYYY-MM-DD-vN`. Bump it whenever a portfolio-level field changes (Level 3).
- After each deploy, confirm the external URL matches the local build (same version string).
