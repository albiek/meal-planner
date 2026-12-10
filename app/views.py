"""Main views: the eight screens from section 4, as placeholders in Phase 1."""
from flask import Blueprint, abort, redirect, render_template, session, url_for

views_bp = Blueprint("views", __name__)

# Order matters: Today, Week, Recipes, Pantry, Shopping, Prep, Settings, plus the ideas page.
PLACEHOLDERS = [
    ("today", "Today", "Tonight's dinner, today's prep tasks and the two main journeys."),
    ("week", "Week", "Seven-day plan: who is eating, meals, draft and swap controls."),
    ("recipes", "Recipes", "Browse, search, add, edit and import recipes."),
    ("what_can_we_make", "What can we make?", "Meal ideas from what is in stock."),
    ("pantry", "Pantry", "Tick what the household has."),
    ("shopping", "Shopping", "This week's list."),
    ("prep", "Prep", "Day-by-day tasks and the weekend batch-cook list."),
    ("settings", "Settings", "Household, preferences, planning rules, regular items, email, AI, backup."),
]


def _require_login():
    if not session.get("logged_in"):
        return redirect(url_for("auth.login"))
    return None


@views_bp.before_request
def protect():
    return _require_login()


@views_bp.route("/")
def today():
    return render_template(
        "placeholder.html",
        title="Today",
        heading="Today",
        description="Tonight's dinner, today's prep tasks and the two main journeys.",
        placeholder=True,
        screens=PLACEHOLDERS,
        active="today",
    )


@views_bp.route("/week")
def week():
    return render_template(
        "placeholder.html",
        title="Week",
        heading="Week",
        description="Seven-day plan: who is eating, meals, draft and swap controls.",
        placeholder=True,
        screens=PLACEHOLDERS,
        active="week",
    )


@views_bp.route("/recipes")
def recipes():
    return render_template(
        "placeholder.html",
        title="Recipes",
        heading="Recipes",
        description="Browse, search, add, edit and import recipes.",
        placeholder=True,
        screens=PLACEHOLDERS,
        active="recipes",
    )


@views_bp.route("/what-can-we-make")
def what_can_we_make():
    return render_template(
        "placeholder.html",
        title="What can we make?",
        heading="What can we make?",
        description="Meal ideas from what is in stock.",
        placeholder=True,
        screens=PLACEHOLDERS,
        active="what_can_we_make",
    )


@views_bp.route("/pantry")
def pantry():
    return render_template(
        "placeholder.html",
        title="Pantry",
        heading="Pantry",
        description="Tick what the household has.",
        placeholder=True,
        screens=PLACEHOLDERS,
        active="pantry",
    )


@views_bp.route("/shopping")
def shopping():
    return render_template(
        "placeholder.html",
        title="Shopping",
        heading="Shopping",
        description="This week's list.",
        placeholder=True,
        screens=PLACEHOLDERS,
        active="shopping",
    )


@views_bp.route("/prep")
def prep():
    return render_template(
        "placeholder.html",
        title="Prep",
        heading="Prep",
        description="Day-by-day tasks and the weekend batch-cook list.",
        placeholder=True,
        screens=PLACEHOLDERS,
        active="prep",
    )


@views_bp.route("/settings")
def settings():
    return render_template(
        "placeholder.html",
        title="Settings",
        heading="Settings",
        description="Household, preferences, planning rules, regular items, email, AI, backup.",
        placeholder=True,
        screens=PLACEHOLDERS,
        active="settings",
    )
