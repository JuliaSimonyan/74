
import re
import streamlit as st


# Սկզբնական արժեքներ
if "registered" not in st.session_state:
    st.session_state.registered = False

if "registered_email" not in st.session_state:
    st.session_state.registered_email = ""

if "registered_name" not in st.session_state:
    st.session_state.registered_name = ""

if "registered_surname" not in st.session_state:
    st.session_state.registered_surname = ""

if "registered_subjects" not in st.session_state:
    st.session_state.registered_subjects = []

if "registered_community" not in st.session_state:
    st.session_state.registered_community = ""


# Գրանցման տվյալների ստուգում
def check_registration(email, password):
    email = email.strip()

    gmail_pattern = r"^[a-zA-Z0-9._%+-]+@gmail\.com$"

    if not re.match(gmail_pattern, email):
        return "Սխալ․ մուտքագրեք վավեր @gmail.com հասցե։"

    if len(password) < 8:
        return "Գաղտնաբառը պետք է լինի առնվազն 8 նիշ։"

    if not any(char.isdigit() for char in password):
        return "Գաղտնաբառը պետք է պարունակի գոնե մեկ թիվ։"

    if not any(char.isupper() for char in password):
        return "Գաղտնաբառը պետք է պարունակի գոնե մեկ մեծատառ։"

    return None


# Էջի ձևավորում
st.markdown("""
<style>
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
    background: linear-gradient(135deg, #eaf6ff, #d6edff);
}

.register-title {
    text-align: center;
    color: #174a75;
    font-size: 34px;
    font-weight: 700;
    margin-bottom: 8px;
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
    box-shadow: 0 8px 25px rgba(40, 100, 150, 0.10);
}

.stButton button,
[data-testid="stFormSubmitButton"] button {
    background: #287fbd;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

.stButton button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background: #17649d;
    color: white;
}
</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="register-title">Գրանցում</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="register-subtitle">'
    'Ստեղծիր քո հաշիվը և սկսիր սովորել։'
    '</div>',
    unsafe_allow_html=True
)


# Եթե գրանցումն արդեն հաջողվել է
if st.session_state.registered:

    st.success("Գրանցումը հաջողվեց։ Բարի գալուստ։")

    st.subheader("Քո կրթական պրոֆիլը")

    st.write(f"**Անուն:** {st.session_state.registered_name}")
    st.write(f"**Ազգանուն:** {st.session_state.registered_surname}")
    st.write(f"**Gmail:** {st.session_state.registered_email}")
    st.write(
        f"**Առարկաներ:** {', '.join(st.session_state.registered_subjects)}"
    )
    st.write(f"**Համայնք:** {st.session_state.registered_community}")

    if st.button("Վերադառնալ գլխավոր էջ 🏠", use_container_width=True):
        st.switch_page("Eva.py")

    if st.button("Մուտք գործել 🔐", use_container_width=True):
        st.switch_page("login.py")


else:

    with st.form("registration_form"):

        st.subheader("Անձնական տվյալներ")

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input(
                "Անուն",
                placeholder="Մուտքագրեք ձեր անունը"
            )

        with col2:
            surname = st.text_input(
                "Ազգանուն",
                placeholder="Մուտքագրեք ձեր ազգանունը"
            )

        email = st.text_input(
            "Gmail հասցե",
            placeholder="example@gmail.com"
        )

        password = st.text_input(
            "Գաղտնաբառ",
            type="password",
            placeholder="Ստեղծեք գաղտնաբառ"
        )

        confirm_password = st.text_input(
            "Կրկնեք գաղտնաբառը",
            type="password",
            placeholder="Կրկին մուտքագրեք գաղտնաբառը"
        )

        st.divider()

        st.subheader("Կրթական տվյալներ")

        subjects = st.multiselect(
            "Ո՞ր հիմնական առարկաներն եք ուսումնասիրում։",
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
            ],
            placeholder="Ընտրեք ձեր առարկաները"
        )

        community = st.text_input(
            "Համայնք",
            placeholder="Օրինակ՝ Վանաձոր"
        )

        submitted = st.form_submit_button(
            "Գրանցվել →",
            use_container_width=True
        )

    # Տվյալների ստուգում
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

        else:
            error = check_registration(email, password)

            if error:
                st.error(error)

            elif password != confirm_password:
                st.error("Գաղտնաբառերը չեն համընկնում։")

            else:
                # Պահպանում ենք տվյալները session state-ում
                st.session_state.registered = True
                st.session_state.registered_email = email.strip().lower()
                st.session_state.registered_name = name.strip()
                st.session_state.registered_surname = surname.strip()
                st.session_state.registered_subjects = subjects
                st.session_state.registered_community = community.strip()

                st.success("Տվյալները ճիշտ են, գրանցումը հաջողվեց։")
                st.rerun()


