"""Authentication: one shared household login (ACC-1, ACC-2, SEC-1)."""
from datetime import datetime, timedelta, timezone

from flask import (
    Blueprint,
    current_app,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from app import get_session
from app.models import get_setting, set_setting

auth_bp = Blueprint("auth", __name__)

PASSWORD_SETTING_KEY = "household_password_hash"
FAILED_ATTEMPTS_KEY = "login_failed_attempts"
LOCKOUT_UNTIL_KEY = "login_lockout_until"


def _now():
    return datetime.now(timezone.utc)


def password_set():
    with get_session() as s:
        return get_setting(s, PASSWORD_SETTING_KEY) is not None


def set_password(password):
    with get_session() as s:
        set_setting(s, PASSWORD_SETTING_KEY, generate_password_hash(password))
        set_setting(s, FAILED_ATTEMPTS_KEY, "0")
        set_setting(s, LOCKOUT_UNTIL_KEY, "")


def _locked_out():
    with get_session() as s:
        until = get_setting(s, LOCKOUT_UNTIL_KEY)
        if not until:
            return False
        try:
            until_dt = datetime.fromisoformat(until)
        except ValueError:
            return False
        return until_dt > _now()


def _record_failure():
    cfg = current_app.config
    with get_session() as s:
        attempts = int(get_setting(s, FAILED_ATTEMPTS_KEY, "0") or "0") + 1
        set_setting(s, FAILED_ATTEMPTS_KEY, str(attempts))
        if attempts >= cfg["LOGIN_MAX_ATTEMPTS"]:
            lock_until = _now() + timedelta(seconds=cfg["LOGIN_LOCKOUT_SECONDS"])
            set_setting(s, LOCKOUT_UNTIL_KEY, lock_until.isoformat())
            set_setting(s, FAILED_ATTEMPTS_KEY, "0")


def _clear_failures():
    with get_session() as s:
        set_setting(s, FAILED_ATTEMPTS_KEY, "0")
        set_setting(s, LOCKOUT_UNTIL_KEY, "")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if session.get("logged_in"):
        return redirect(url_for("views.today"))

    if not password_set():
        return render_template(
            "auth/login.html",
            error="No password set yet. Run: python -m app.cli set-password",
            show_password_form=False,
        )

    error = None
    if request.method == "POST":
        if _locked_out():
            error = "Too many attempts. Please wait a while and try again."
        else:
            password = request.form.get("password", "")
            with get_session() as s:
                stored = get_setting(s, PASSWORD_SETTING_KEY)
            if stored and check_password_hash(stored, password):
                _clear_failures()
                session.clear()
                session["logged_in"] = True
                session.permanent = True
                return redirect(url_for("views.today"))
            _record_failure()
            error = "Wrong password."

    return render_template(
        "auth/login.html",
        error=error,
        show_password_form=True,
    )


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
