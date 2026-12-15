import streamlit as st


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_email" not in st.session_state:
    st.session_state.user_email = ""


# =========================
# LOGIN PAGE DESIGN
# =========================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+Armenian:wght@400;500;600;700;800&display=swap');
header {
    display: none;
}

[data-testid="stHeader"] {
    display: none;
}

[data-testid="stToolbar"] {
    display: none;
}
.stApp {
    background: #eaf8fc;
    font-family: 'Noto Serif Armenian', Georgia, serif;
}

.login-wrapper {
    max-width: 520px;
    margin: 45px auto 30px;
    padding: 38px;
    background: white;
    border-radius: 24px;
    border: 1px solid #dcecf3;
    box-shadow: 0 12px 40px rgba(32, 73, 100, 0.10);
}

.login-heading {
    text-align: center;
    color: #173b5e;
    font-size: 32px;
    font-weight: 800;
    margin-bottom: 10px;
}

.login-subtitle {
    text-align: center;
    color: #718096;
    font-size: 15px;
    line-height: 1.8;
    margin-bottom: 25px;
}

.login-icon {
    text-align: center;
    font-size: 48px;
    margin-bottom: 15px;
}

.stTextInput input {
    border-radius: 12px;
    border: 1px solid #d4e5ef;
    padding: 12px;
}

.stTextInput input:focus {
    border-color: #2463a6;
    box-shadow: 0 0 0 2px rgba(36,99,166,0.1);
}

.stFormSubmitButton button {
    background: #2463a6;
    color: white;
    border: none;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
    transition: 0.3s;
}

.stFormSubmitButton button:hover {
    background: #174b83;
    color: white;
    transform: translateY(-2px);
}

.stButton button {
    border-radius: 12px;
    font-weight: 600;
}

.login-footer {
    text-align: center;
    color: #718096;
    margin-top: 20px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# =========================
# LOGIN FORM
# =========================

if st.session_state.logged_in:

    st.markdown("""
    <div class="login-wrapper">
        <div class="login-heading">Բարի գալուստ!</div>
        <div class="login-subtitle">
            Դուք հաջողությամբ մուտք եք գործել։
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.success(f"Մուտք գործած օգտատեր՝ {st.session_state.user_email}")

    if st.button("Դուրս գալ (Logout)", use_container_width=True):

        st.session_state.logged_in = False
        st.session_state.user_email = ""

        st.rerun()

else:

    st.html("""
    <div class="login-wrapper">

        <div class="login-heading">
            Մուտք գործել
        </div>

        <div class="login-subtitle">
            Բարի գալուստ «Սովորիր անսահման»։
            Մուտքագրեք ձեր տվյալները։
        </div>

    </div>
    """)

    # Login form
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

        remember_me = st.checkbox("Հիշել ինձ")

        submitted = st.form_submit_button(
            "Մուտք գործել →",
            use_container_width=True
        )

    if submitted:

        clean_email = email.strip().lower()

        if not clean_email or not password:

            st.error("Խնդրում ենք լրացնել բոլոր դաշտերը։")

        elif not clean_email.endswith("@gmail.com"):

            st.error("Խնդրում ենք մուտքագրել վավեր Gmail հասցե։")

        elif len(password) < 6:

            st.error("Գաղտնաբառը պետք է լինի առնվազն 6 նիշ։")

        else:

            # Demonstration only: real authentication
            # will be connected to SQLite later.

            st.session_state.logged_in = True
            st.session_state.user_email = clean_email

            st.success("Մուտքը հաջողությամբ կատարվեց!")

            st.rerun()

    st.markdown("""
    <div class="login-footer">
        Դեռ չունե՞ք հաշիվ։
        Ընտրեք վերևի «Գրանցում» բաժինը։
    </div>
    """, unsafe_allow_html=True)
