
import streamlit as st
import extra_streamlit_components as stx
import sqlite3
import hashlib
import secrets

from datetime import datetime, timedelta, timezone


# =====================================
# CONFIGURATION
# =====================================

DB_NAME = "streamed_users.db"
COOKIE_NAME = "streamed_session"
SESSION_HOURS = 1

st.set_page_config(
    page_title="Մուտք | StreamEd",
    page_icon="📚",
    layout="centered"
)


# =====================================
# COOKIE MANAGER
# IMPORTANT: NO CACHING!
# =====================================

cookie_manager = stx.CookieManager(
    key="streamed_cookie_manager"
)

cookies = cookie_manager.get_all()

if cookies is None:
    st.info("Բեռնվում է մուտքի սեսիան...")
    st.stop()


# =====================================
# DATABASE
# =====================================

def get_connection():
    conn = sqlite3.connect(DB_NAME, timeout=20)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_sessions():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS login_sessions (
                token_hash TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                expires_at TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


initialize_sessions()


# =====================================
# TOKEN SECURITY
# =====================================

def hash_token(token):

    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()


# =====================================
# VERIFY LOGIN
# =====================================

def verify_login(email, password):

    email = email.strip().lower()

    with get_connection() as conn:

        user = conn.execute("""
            SELECT * FROM users
            WHERE email = ?
        """, (email,)).fetchone()

    if user is None:
        return None

    entered_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(user["password_salt"]),
        310000
    ).hex()

    if not secrets.compare_digest(
        entered_hash,
        user["password_hash"]
    ):
        return None

    return {
        "id": user["id"],
        "name": user["name"],
        "surname": user["surname"],
        "email": user["email"],
        "subjects": user["subjects"].split(",")
            if user["subjects"] else [],
        "community": user["community"]
    }


# =====================================
# CREATE SESSION
# =====================================

def create_session(user_id):

    token = secrets.token_urlsafe(32)

    expiry = (
        datetime.now(timezone.utc)
        + timedelta(hours=SESSION_HOURS)
    )

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO login_sessions
            (token_hash, user_id, expires_at, created_at)
            VALUES (?, ?, ?, ?)
        """, (
            hash_token(token),
            user_id,
            expiry.isoformat(),
            datetime.now(timezone.utc).isoformat()
        ))

    return token, expiry


# =====================================
# RESTORE SESSION
# =====================================

def restore_session(token):

    if not token:
        return None

    with get_connection() as conn:

        user = conn.execute("""
            SELECT
                users.id,
                users.name,
                users.surname,
                users.email,
                users.subjects,
                users.community,
                login_sessions.expires_at

            FROM login_sessions

            JOIN users
            ON users.id = login_sessions.user_id

            WHERE login_sessions.token_hash = ?
        """, (hash_token(token),)).fetchone()

        if user is None:
            return None

        expiry = datetime.fromisoformat(
            user["expires_at"]
        )

        if expiry.tzinfo is None:
            expiry = expiry.replace(
                tzinfo=timezone.utc
            )

        if datetime.now(timezone.utc) >= expiry:

            conn.execute("""
                DELETE FROM login_sessions
                WHERE token_hash = ?
            """, (hash_token(token),))

            return None

    return {
        "id": user["id"],
        "name": user["name"],
        "surname": user["surname"],
        "email": user["email"],
        "subjects": user["subjects"].split(",")
            if user["subjects"] else [],
        "community": user["community"]
    }


# =====================================
# LOGOUT
# =====================================

def logout():

    token = cookies.get(COOKIE_NAME)

    if token:

        with get_connection() as conn:

            conn.execute("""
                DELETE FROM login_sessions
                WHERE token_hash = ?
            """, (hash_token(token),))

    cookie_manager.delete(COOKIE_NAME)

    for key in [
        "logged_in",
        "user",
        "user_email"
    ]:
        st.session_state.pop(key, None)

    st.rerun()


# =====================================
# RESTORE LOGIN AFTER REFRESH
# =====================================

if not st.session_state.get("logged_in", False):

    saved_token = cookies.get(COOKIE_NAME)

    if saved_token:

        user = restore_session(saved_token)

        if user:

            st.session_state.logged_in = True
            st.session_state.user = user
            st.session_state.user_email = user["email"]

        else:

            cookie_manager.delete(COOKIE_NAME)


# =====================================
# PAGE DESIGN
# =====================================

st.markdown("""
<style>

header, footer, [data-testid="stToolbar"] {
    display: none;
}

.stApp {
    background: #eaf8fc;
    font-family: Georgia, serif;
}

.login-wrapper {
    max-width: 520px;
    margin: 45px auto 30px;
    padding: 38px;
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
    margin-bottom: 25px;
}

.stTextInput input {
    border-radius: 12px;
}

.stFormSubmitButton button,
.stButton button {
    background: #2463a6;
    color: white;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# LOGGED-IN PAGE
# =====================================

if st.session_state.get("logged_in", False):

    user = st.session_state.user

    st.markdown("""
    <div class="login-wrapper">

        <div class="login-heading">
            Բարի գալուստ!
        </div>

        <div class="login-subtitle">
            Դուք հաջողությամբ մուտք եք գործել StreamEd։
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.success(
        f"Բարի գալուստ, {user['name']} {user['surname']}!"
    )

    st.write("**Gmail:**", user["email"])

    st.write(
        "**Առարկաներ:**",
        ", ".join(user["subjects"])
    )

    st.write(
        "**Համայնք:**",
        user["community"]
    )

    st.info("Ձեր մուտքի սեսիան գործում է մեկ ժամ։")

    st.button(
        "Դուրս գալ (Logout)",
        on_click=logout,
        use_container_width=True
    )


# =====================================
# LOGIN FORM
# =====================================

else:

    st.markdown("""
    <div class="login-wrapper">

        <div class="login-heading">
            Մուտք գործել
        </div>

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
            placeholder="example@gmail.com"
        )

        password = st.text_input(
            "Գաղտնաբառ",
            type="password",
            placeholder="Մուտքագրեք գաղտնաբառը"
        )

        submitted = st.form_submit_button(
            "Մուտք գործել →",
            use_container_width=True
        )

    if submitted:

        if not email.strip() or not password:

            st.error(
                "Խնդրում ենք լրացնել բոլոր դաշտերը։"
            )

        else:

            user = verify_login(email, password)

            if user is None:

                st.error(
                    "Սխալ Gmail կամ գաղտնաբառ։ "
                    "Եթե գրանցված չեք, նախ գրանցվեք։"
                )

            else:

                token, expiry = create_session(
                    user["id"]
                )

                cookie_manager.set(
                    COOKIE_NAME,
                    token,
                    expires_at=expiry.replace(
                        tzinfo=None
                    ),
                    key="streamed_session_set"
                )

                st.session_state.logged_in = True
                st.session_state.user = user
                st.session_state.user_email = user["email"]

                st.success("Մուտքը հաջողվեց։")

                st.rerun()


# =====================================
# REGISTRATION NAVIGATION
# =====================================

if not st.session_state.get("logged_in", False):

    st.markdown("""
    <div style="text-align:center;color:#718096;">
        Դեռ չունե՞ք հաշիվ։
        Նախ գրանցվեք StreamEd-ում։
    </div>
    """, unsafe_allow_html=True)

    if st.button(
        "Գրանցվել 📝",
        use_container_width=True
    ):
        st.switch_page("register.py")
