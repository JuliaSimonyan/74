
import streamlit as st
from datetime import datetime, timedelta
from auth import login_user, user_exists

st.set_page_config(
    page_title="Մուտք | StreamEd",
    page_icon="📚",
    layout="centered"
)

# -----------------------------
# SESSION INITIALIZATION
# -----------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_email" not in st.session_state:
    st.session_state.user_email = ""

if "login_expiry" not in st.session_state:
    st.session_state.login_expiry = None


# -----------------------------
# SESSION EXPIRATION
# -----------------------------

if st.session_state.logged_in:

    expiry = st.session_state.login_expiry

    if not expiry or datetime.now() > expiry:
        st.session_state.logged_in = False
        st.session_state.user_email = ""
        st.session_state.login_expiry = None
        st.rerun()


# -----------------------------
# PAGE DESIGN
# -----------------------------

st.markdown("""
<style>
header, footer, [data-testid="stToolbar"] {
    display: none;
}

.stApp {
    background: #eaf8fc;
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
}

.login-subtitle {
    color: #718096;
    font-size: 15px;
    margin-bottom: 25px;
}

.stFormSubmitButton button {
    background: #2463a6;
    color: white;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# LOGOUT
# -----------------------------

def logout():
    st.session_state.logged_in = False
    st.session_state.user_email = ""
    st.session_state.login_expiry = None
    st.rerun()


# -----------------------------
# LOGIN SCREEN
# -----------------------------

if not st.session_state.logged_in:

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
            placeholder="example@gmail.com"
        )

        password = st.text_input(
            "Գաղտնաբառ",
            type="password"
        )

        submitted = st.form_submit_button(
            "Մուտք գործել →",
            use_container_width=True
        )

    if submitted:

        if not email.strip() or not password:
            st.error("Խնդրում ենք լրացնել բոլոր դաշտերը։")

        elif not user_exists(email):
            st.error(
                "Այս օգտատերը գրանցված չէ։ "
                "Խնդրում ենք նախ գրանցվել։"
            )

            if st.button("Գրանցվել 📝"):
                st.switch_page("register.py")

        else:
            success, user = login_user(email, password)

            if success:

                st.session_state.logged_in = True
                st.session_state.user_email = user["email"]
                st.session_state.user = user

                # One-hour login session
                st.session_state.login_expiry = (
                    datetime.now() + timedelta(hours=1)
                )

                st.success("Մուտքը հաջողվեց։")
                st.rerun()

            else:
                st.error("Սխալ Gmail կամ գաղտնաբառ։")

    st.markdown(
        "<div style='text-align:center;color:#718096;'>"
        "Դեռ չունե՞ք հաշիվ։ Գրանցվեք StreamEd-ում։"
        "</div>",
        unsafe_allow_html=True
    )

    if st.button("Ստեղծել հաշիվ"):
        st.switch_page("register.py")


# -----------------------------
# LOGGED-IN SCREEN
# -----------------------------

else:

    user = st.session_state.user

    st.markdown("""
    <div class="login-wrapper">
        <div class="login-heading">Բարի գալուստ!</div>
        <div class="login-subtitle">
            Դուք հաջողությամբ մուտք եք գործել StreamEd։
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.success(
        f"Բարի գալուստ, {user['name']} {user['surname']}!"
    )

    st.write("**Gmail:**", user["email"])
    st.write("**Առարկաներ:**", ", ".join(user["subjects"]))
    st.write("**Համայնք:**", user["community"])

    st.button(
        "Դուրս գալ (Logout)",
        on_click=logout,
        use_container_width=True
    )
