
import streamlit as st
from auth import register_user

st.set_page_config(
    page_title="Գրանցում | StreamEd",
    page_icon="📚",
    layout="centered"
)

st.markdown("""
<style>
header, footer, [data-testid="stToolbar"] {
    display: none;
}

.stApp {
    background: linear-gradient(135deg, #eaf6ff, #d6edff);
}

.register-title {
    text-align: center;
    color: #174a75;
    font-size: 34px;
    font-weight: 700;
}

.register-subtitle {
    text-align: center;
    color: #54738d;
    margin-bottom: 25px;
}

[data-testid="stForm"] {
    background: white;
    padding: 28px;
    border-radius: 18px;
    border: 1px solid #d5e8f7;
    box-shadow: 0 8px 25px rgba(40,100,150,.10);
}

.stFormSubmitButton button {
    background: #287fbd;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="register-title">Գրանցում</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="register-subtitle">Ստեղծիր քո հաշիվը և սկսիր սովորել։</div>',
    unsafe_allow_html=True
)

with st.form("registration_form"):

    st.subheader("Անձնական տվյալներ")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Անուն")

    with col2:
        surname = st.text_input("Ազգանուն")

    email = st.text_input("Gmail հասցե")

    password = st.text_input(
        "Գաղտնաբառ",
        type="password"
    )

    confirm_password = st.text_input(
        "Կրկնեք գաղտնաբառը",
        type="password"
    )

    st.divider()

    st.subheader("Կրթական տվյալներ")

    subjects = st.multiselect(
        "Ո՞ր առարկաներն եք ուսումնասիրում։",
        [
            "Մաթեմատիկա",
            "Ֆիզիկա",
            "Քիմիա",
            "Կենսաբանություն",
            "Ինֆորմատիկա",
            "Հայոց լեզու",
            "Գրականություն",
            "Պատմություն",
            "Աշխարհագրություն",
            "Անգլերեն"
        ]
    )

    community = st.text_input("Համայնք")

    submitted = st.form_submit_button(
        "Գրանցվել →",
        use_container_width=True
    )

if submitted:

    if not all([
        name.strip(),
        surname.strip(),
        email.strip(),
        password,
        confirm_password,
        subjects,
        community.strip()
    ]):
        st.error("Խնդրում ենք լրացնել բոլոր դաշտերը։")

    elif password != confirm_password:
        st.error("Գաղտնաբառերը չեն համընկնում։")

    else:
        success, message = register_user(
            name,
            surname,
            email,
            password,
            subjects,
            community
        )

        if success:
            st.success(message)
            st.info("Այժմ կարող եք մուտք գործել։")

            if st.button("Մուտք գործել 🔐"):
                st.switch_page("login.py")

        else:
            st.error(message)

st.markdown("---")

if st.button("Վերադառնալ գլխավոր էջ 🏠"):
    st.switch_page("Eva.py")
