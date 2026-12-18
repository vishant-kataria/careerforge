"""Run python test_auth.py to exercise CareerForge in an isolated database."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def check_auth():
    import streamlit as st
    from streamlit.testing.v1 import AppTest

    st.secrets = {}
    import database as db

    assert not db.USE_POSTGRES
    db.create_user("legacy")
    old_hash = hashlib.sha256(b"abc").hexdigest()
    db._run("UPDATE users SET password_hash=%s WHERE username=%s", (old_hash, "legacy"))
    assert not db.authenticate_user("legacy", "incorrect")
    assert db.authenticate_user("legacy", "abc")
    assert db.authenticate_user("legacy", "abc")
    row = db._run("SELECT password_hash FROM users WHERE username=%s", ("legacy",), fetch_one=True)
    assert row["password_hash"].startswith("pbkdf2")

    app = AppTest.from_file("app.py", default_timeout=30)
    app.query_params["page"] = "signin"
    app.run()

    def submit(label):
        next(button for button in app.button if button.label == label).click().run()
        assert not app.exception, app.exception

    submit("Create account")
    app.text_input(key="su_name").set_value("Test")
    app.text_input(key="su_email").set_value("test@example.com")
    app.text_input(key="su_user").set_value("testuser")
    app.text_input(key="su_pass").set_value("testing123")
    submit("Create Account")
    assert app.session_state["authenticated"]
    submit("Logout")
    submit("Create account")
    for username, email, password, expected in (
        ("testuser", "test@example.com", "wrongpass", False),
        ("testuser", "other@example.com", "testing123", False),
        ("otheruser", "test@example.com", "testing123", False),
        ("testuser", "test@example.com", "testing123", True),
    ):
        app.text_input(key="su_name").set_value("Changed")
        app.text_input(key="su_email").set_value(email)
        app.text_input(key="su_user").set_value(username)
        app.text_input(key="su_pass").set_value(password)
        submit("Create Account")
        assert app.session_state["authenticated"] == expected
    assert app.session_state["full_name"] == "Test"
    assert db._run("SELECT COUNT(*) AS n FROM users WHERE username=%s", ("testuser",), fetch_one=True)["n"] == 1
    submit("Logout")
    for password in ("incorrect", "testing123"):
        app.text_input(key="si_user").set_value("testuser")
        app.text_input(key="si_pass").set_value(password)
        submit("Sign In")
        assert app.session_state["authenticated"] == (password == "testing123")
    print("Authentication checks passed")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        for filename in ("app.py", "database.py", "test_auth.py"):
            shutil.copy(Path(__file__).with_name(filename), folder)
        subprocess.run([sys.executable, "-c", "import test_auth; test_auth.check_auth()"],
                       cwd=folder, check=True)
