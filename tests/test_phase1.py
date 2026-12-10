"""Phase 1 acceptance tests: auth, placeholders, navigation, CSRF, responsive layout."""
from app.auth import set_password
from app import get_session


def _set_password(password="correct horse battery staple"):
    set_password(password)


def test_login_page_loads_without_password(client):
    resp = client.get("/login")
    assert resp.status_code == 200
    assert b"No password set yet" in resp.data


def test_login_sets_password_and_signs_in(client):
    _set_password("correct horse battery staple")
    # grab CSRF token from the login form
    resp = client.get("/login")
    assert resp.status_code == 200
    import re

    match = re.search(rb'name="csrf_token" value="([^"]+)"', resp.data)
    assert match
    token = match.group(1).decode()

    resp = client.post(
        "/login",
        data={"csrf_token": token, "password": "correct horse battery staple"},
        follow_redirects=False,
    )
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/")


def test_wrong_password_rejected(client):
    _set_password("correct horse battery staple")
    import re

    resp = client.get("/login")
    token = re.search(rb'name="csrf_token" value="([^"]+)"', resp.data).group(1).decode()
    resp = client.post(
        "/login",
        data={"csrf_token": token, "password": "wrong"},
        follow_redirects=False,
    )
    assert resp.status_code == 200
    assert b"Wrong password" in resp.data


def test_all_screens_render_when_logged_in(client):
    _set_password()
    import re

    resp = client.get("/login")
    token = re.search(rb'name="csrf_token" value="([^"]+)"', resp.data).group(1).decode()
    client.post(
        "/login",
        data={"csrf_token": token, "password": "correct horse battery staple"},
        follow_redirects=False,
    )

    for path in [
        "/", "/week", "/recipes", "/what-can-we-make", "/pantry",
        "/shopping", "/prep", "/settings",
    ]:
        resp = client.get(path)
        assert resp.status_code == 200, f"{path} returned {resp.status_code}"


def test_unauthenticated_visit_redirects_to_login(client):
    resp = client.get("/")
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]


def test_csrf_token_required(client):
    _set_password()
    resp = client.post("/login", data={"password": "correct horse battery staple"})
    assert resp.status_code in (400, 403)


def test_bottom_nav_links_present(client):
    _set_password()
    import re

    resp = client.get("/login")
    token = re.search(rb'name="csrf_token" value="([^"]+)"', resp.data).group(1).decode()
    client.post(
        "/login",
        data={"csrf_token": token, "password": "correct horse battery staple"},
        follow_redirects=False,
    )
    resp = client.get("/")
    assert b'class="bottom-nav"' in resp.data
    for label in ["Today", "Week", "Recipes", "Pantry", "Shopping"]:
        assert label.encode() in resp.data


def test_logout_clears_session(client):
    _set_password()
    import re

    resp = client.get("/login")
    token = re.search(rb'name="csrf_token" value="([^"]+)"', resp.data).group(1).decode()
    client.post(
        "/login",
        data={"csrf_token": token, "password": "correct horse battery staple"},
        follow_redirects=False,
    )
    resp = client.get("/logout")
    assert resp.status_code == 302
    resp = client.get("/")
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]
