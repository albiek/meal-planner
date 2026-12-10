# PROGRESS

Current phase: Phase 1 (Foundation) — done, pending final commit

## Requirement IDs finished

- ACC-1 — One shared household login, 30-day session, no public sign-up
- ACC-2 — Password set/reset via `python -m app.cli set-password`, secure hash, throttled login (5 attempts, 15-minute lockout)
- SEC-1 — CSRF protection on all forms (flask-wtf), secure cookie flag behind SECURE_COOKIES=1, secrets in env vars
- PRIV-1 — No adverts, tracking or analytics; household data stays on the server
- UX-1 — Phone-width (360 px) and desktop layout, bottom nav on mobile, top nav on desktop, 44 px minimum tap targets, no sideways scrolling
- UX-2 — Readable contrast, labelled fields, keyboard-navigable, skip link, no colour-only cues
- UX-3 — Plain UK English, weeks start Monday (later phases), dates as "Mon 14 Dec" (later phases)

## Decisions made

- Port 5001 by default (port 5000 is blocked by macOS AirPlay Receiver on the dev machine). Override with PORT env var.
- SQLite database lives in data/meal_planner.db (MEAL_PLANNER_DATA_DIR to override).
- htmx vendored locally (app/static/js/htmx.min.js), no CDN dependency.
- Alembic is declared in dependencies but no migrations are set up yet; tables are created from models for now. Add Alembic migrations when the first schema change lands (Phase 2).
- Login throttling is stored in the settings table (in the SQLite DB) so it survives restarts.

## Next phase

Phase 2: Recipes and ingredients (REC-1, REC-2, REC-3, REC-7, REC-8, PAN-5, UNIT-1..6)
