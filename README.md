# Family Meal Planner

A private web app that helps one UK household decide what to have for dinner,
plan the coming week and know what to buy.

Currently built: **Phase 1 (Foundation)**. Every screen exists as a placeholder;
the login works and the navigation works on phone and desktop. Recipes, planning,
pantry and shopping lists come in later phases.

## Requirements

- Python 3.12 or newer
- Docker and Docker Compose (optional, for the containerised run)

## Quick start (without Docker)

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'

# Set the household password (run once, or again to reset it)
python -m app.cli set-password

# Start the app
python -m app.cli run
```

Then open http://127.0.0.1:5001 in a browser.

> Port 5001 is used by default because port 5000 is often blocked by AirPlay
> Receiver on macOS. Override with the PORT environment variable.

## Quick start (with Docker)

```bash
docker compose up --build
```

The app is available at http://localhost:5001. The SQLite database and any
photos are stored in the `meal-planner-data` volume (or ./data if you use a
bind mount), so data survives container restarts.

## Configuration

Secrets and environment-specific settings come from environment variables.
Copy `.env.example` to `.env` and edit it (never commit `.env`).

| Variable | Default | Purpose |
|---|---|---|
| SECRET_KEY | dev-only value | Flask session signing key. Set a long random value in production. |
| SECURE_COOKIES | 0 | Set to 1 when running over HTTPS to mark session cookies Secure. |
| MEAL_PLANNER_DATA_DIR | ./data | Where the SQLite database lives. |
| PORT | 5001 | Port for `python -m app.cli run`. |
| DATABASE_URL | sqlite:///<data dir>/meal_planner.db | Full SQLAlchemy URL. |
| OLLAMA_BASE_URL | http://localhost:11434 | AI provider address (Phase 8). |
| OLLAMA_TEXT_MODEL | (empty) | Text model name (Phase 8). |
| OLLAMA_IMAGE_MODEL | (empty) | Image-capable model name (Phase 8). |

## Tests

```bash
source .venv/bin/activate
python -m pytest
```

## Security notes

- One shared household password protects every page. There is no public sign-up.
- The password is stored as a secure hash (werkzeug), never in plain text.
- Login is throttled: 5 failed attempts locks the form for 15 minutes.
- All forms are protected against CSRF.
- Run over HTTPS and set SECURE_COOKIES=1 when you expose the app beyond the
  home network. Do not expose the app or Ollama directly to the public internet.

## Project layout

```
app/            Application code
  templates/    Jinja2 templates (server-rendered)
  static/       CSS, JS (htmx is vendored)
  auth.py       Login, logout, password setup
  views.py      Screens (placeholders in Phase 1)
  models.py     SQLAlchemy models
  config.py     Configuration
  cli.py        Command-line interface
tests/          pytest suite
data/           Local SQLite database (gitignored)
```

## Status

Phase 1 (Foundation) is complete. See PROGRESS.md for the full requirement list
and what is still to come.
