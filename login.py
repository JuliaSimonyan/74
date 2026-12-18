import hashlib
import secrets
import sqlite3
from datetime import datetime, timedelta, timezone

import extra_streamlit_components as stx
import streamlit as st

# This login page uses the SAME database and users table as your existing auth.py.
DB_NAME = "streamed_users.db"
COOKIE_NAME = "streamed_session"
SESSION_HOURS = 1


# -----------------------------
# STREAMLIT PAGE
# -----------------------------
st.set_page_config(
    page_title="Մուտք | StreamEd",
    page_icon="📚",
    layout="centered",
)

# Cookie contains only a random, unguessable session token.
# No password or personal information is stored in the browser cookie.

# Cache the component so it keeps the same identity across reruns.
@st.cache_resource
def get_cookie_manager():
    return stx.CookieManager(key="streamed_cookie_manager")

cookie_manager = get_cookie_manager()

# Read browser cookies. The cookie contains only a random session token,
# never the user's password.
browser_cookies = cookie_manager.get_all()


# -----------------------------
# DATABASE / SESSION HELPERS
# -----------------------------
def get_connection():
    conn = sqlite3.connect(DB_NAME, timeout=15)
    conn.row_factory = sqlite3.Row
    return conn


def ensure_sessions_table():
    """Create the session table without changing your existing users table."""
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS login_sessions (
                token_hash TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                expires_at TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)


def token_digest(token):
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def find_user_by_credentials(email, password):
    """Check credentials against the password hash created by your auth.py."""
    email = email.strip().lower()

    with get_connection() as conn:
        user = conn.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,),
        ).fetchone()

    if user is None:
        return None

    # Keep these settings identical to the hash_password() in your auth.py.
    salt = user["password_salt"]
    stored_hash = user["password_hash"]

    entered_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        310000,
    ).hex()

    if not secrets.compare_digest(entered_hash, stored_hash):
        return None

    return {
        "id": user["id"],
        "name": user["name"],
        "surname": user["surname"],
        "email": user["email"],
        "subjects": user["subjects"].split(",") if user["subjects"] else [],
        "community": user["community"],
    }


def create_login_session(user_id):
    token = secrets.token_urlsafe(32)
    expires_at = datetime.now(timezone.utc) + timedelta(hours=SESSION_HOURS)

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO login_sessions
                (token_hash, user_id, expires_at, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                token_digest(token),
                user_id,
                expires_at.isoformat(),
                datetime.now(timezone.utc).isoformat(),
            ),
        )

    return token, expires_at


def get_user_from_session(token):
    if not token:
        return None

    now = datetime.now(timezone.utc)

    with get_connection() as conn:
        row = conn.execute(
            """
            SELECT users.id, users.name, users.surname, users.email,
                   users.subjects, users.community, login_sessions.expires_at
            FROM login_sessions
            JOIN users ON users.id = login_sessions.user_id
            WHERE login_sessions.token_hash = ?
            """,
            (token_digest(token),),
        ).fetchone()

        if row is None:
            return None

        expiry = datetime.fromisoformat(row["expires_at"])
        if expiry.tzinfo is None:
            expiry = expiry.replace(tzinfo=timezone.utc)

        if now >= expiry:
            conn.execute(
                "DELETE FROM login_sessions WHERE token_hash = ?",
                (token_digest(token),),
            )
            return None

    return {
        "id": row["id"],
        "name": row["name"],
        "surname": row["surname"],
        "email": row["email"],
        "subjects": row["subjects"].split(",") if row["subjects"] else [],
        "community": row["community"],
    }


def remove_login_session(token):
    if token:
        with get_connection() as conn:
            conn.execute(
                "DELETE FROM login_sessions WHERE token_hash = ?",
                (token_digest(token),),
            )


def clear_login():
    current_token = browser_cookies.get(COOKIE_NAME)
    remove_login_session(current_token)

    cookie_manager.delete(COOKIE_NAME)
    for key in ("logged_in", "user", "user_email"):
        st.session_state.pop(key, None)

    st.rerun()


ensure_sessions_table()


# -----------------------------
# RESTORE LOGIN AFTER REFRESH
# -----------------------------
saved_token = browser_cookies.get(COOKIE_NAME)
if saved_token and not st.session_state.get("logged_in", False):
    restored_user = get_user_from_session(saved_token)
    if restored_user:
        st.session_state.logged_in = True
        st.session_state.user = restored_user
        st.session_state.user_email = restored_user["email"]
    else:
        # Remove an invalid or expired browser cookie.
        cookie_manager.delete(COOKIE_NAME)


# -----------------------------
# DESIGN
# -----------------------------
st.markdown("""
<style>
header, footer, [data-testid="stToolbar"] { display: none; }

.stApp {
    background: #eaf8fc;
    font-family: Georgia, serif;
}

.login-wrapper {
    max-width: 520px;
    margin: 45px auto 25px;
    padding: 34px;
    background: white;
    border-radius: 24px;
    border: 1px solid #dcecf3;
    box-shadow: 0 12px 40px rgba(32,73,100,.10);
    text-align: center;
}

.login-heading {
    color: #173b5e;
    font-size: 32px;
    font-weight: 800;
    margin-bottom: 10px;
}

.login-subtitle {
    color: #718096;
    font-size: 15px;
    line-height: 1.8;
}

.stTextInput input { border-radius: 12px; }

.stFormSubmitButton button, .stButton button {
    background: #2463a6;
    color: white;
    border-radius: 12px;
    min-height: 45px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# LOGGED-IN VIEW
# -----------------------------
if st.session_state.get("logged_in", False):
    user = st.session_state.user

    st.markdown("""
    <div class="login-wrapper">
        <div class="login-heading">Բարի գալուստ!</div>
        <div class="login-subtitle">
            Դուք հաջողությամբ մուտք եք գործել StreamEd։
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.success(f"Բարի գալուստ, {user['name']} {user['surname']}!")
    st.write("**Gmail:**", user["email"])
    st.write("**Առարկաներ:**", ", ".join(user["subjects"]))
    st.write("**Համայնք:**", user["community"])
    st.caption("Մուտքի սեսիան գործում է մեկ ժամ։")

    st.button(
        "Դուրս գալ (Logout)",
        on_click=clear_login,
        use_container_width=True,
    )

else:
    st.markdown("""
    <div class="login-wrapper">
        <div class="login-heading">Մուտք գործել</div>
        <div class="login-subtitle">
            Բարի գալուստ StreamEd։
            <br>
            Մուտքագրեք ձեր տվյալները։
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.form("login_form"):
        email = st.text_input(
            "Gmail հասցե",
            placeholder="example@gmail.com",
        )
        password = st.text_input(
            "Գաղտնաբառ",
            type="password",
            placeholder="Մուտքագրեք գաղտնաբառը",
        )
        submitted = st.form_submit_button(
            "Մուտք գործել →",
            use_container_width=True,
        )

    if submitted:
        if not email.strip() or not password:
            st.error("Խնդրում ենք լրացնել բոլոր դաշտերը։")
        else:
            user = find_user_by_credentials(email, password)

            if user is None:
                st.error(
                    "Սխալ Gmail կամ գաղտնաբառ։ "
                    "Եթե հաշիվ չունեք, նախ գրանցվեք։"
                )
            else:
                token, expiry = create_login_session(user["id"])

                # One-hour browser cookie. It contains only a random token.
                cookie_manager.set(
                    COOKIE_NAME,
                    token,
                    expires_at=expiry.replace(tzinfo=None),
                    path="/",
                    secure=True,
                    same_site="lax",
                )

                st.session_state.logged_in = True
                st.session_state.user = user
                st.session_state.user_email = user["email"]

                st.success("Մուտքը հաջողվեց։")
                st.rerun()

    st.markdown(
        "<div style='text-align:center;color:#718096;margin-top:18px;'>"
        "Դեռ չունե՞ք հաշիվ։ Նախ գրանցվեք StreamEd-ում։"
        "</div>",
        unsafe_allow_html=True,
    )

    if st.button("Գրանցվել 📝", use_container_width=True):
        st.switch_page("register.py")
