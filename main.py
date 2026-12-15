
import streamlit as st

st.set_page_config(
    page_title="Սովորիր անսահման",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================
# PAGES
# =========================

Home = st.Page("Eva.py", title="Գլխավոր էջ", default=True)
Chat = st.Page("chat.py", title="Զրուցարան")
Tests = st.Page("test.py", title="Թեստեր")
Ai = st.Page("ai.py", title="AI օգնական")
Login = st.Page("login.py", title="Մուտք")
Register = st.Page("reg.py", title="Գրանցում")

pages = [
    (Home, "Գլխավոր էջ"),
    (Chat, "Զրուցարան"),
    (Tests, "Թեստեր"),
    (Ai, "AI օգնական"),
    (Login, "Մուտք"),
    (Register, "Գրանցում")
]

pg = st.navigation(
    [Home, Chat, Tests, Ai, Login, Register],
    position="hidden"
)

# =========================
# CSS
# =========================

st.markdown("""
<style>

.stApp {
    background: #eaf6ff;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 1.5rem;
}

.st-emotion-cache-1dj0hjr {
    color: black;
}

.st-emotion-cache-zh2fnc {
    width: 100% !important;
}

/* =========================
   DESKTOP NAVIGATION
========================= */

.st-key-desktop_nav {
    display: block !important;
}

.st-key-mobile_nav {
    display: none !important;
}

.st-key-desktop_nav [data-testid="stHorizontalBlock"] {
    gap: 8px;
}

.st-key-desktop_nav [data-testid="stPageLink"] {
    display: flex;
    justify-content: center;
}

.st-key-desktop_nav [data-testid="stPageLink"] a {
    width: 100%;
    min-width: max-content;
    min-height: 44px;
    padding: 10px 16px;
    border-radius: 12px;
    white-space: nowrap;
    justify-content: center;
    box-sizing: border-box;
}

.st-key-desktop_nav [data-testid="stPageLink"] a:hover {
    background: #d9efff;
    border-color: #9bcce9;
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(40, 100, 150, 0.13);
}

/* =========================
   MOBILE NAVIGATION
========================= */

@media (max-width: 650px) {

    [data-testid="stMainBlockContainer"] {
        padding: 1rem 0.7rem;
    }

    /* Hide desktop navbar completely */
    .st-key-desktop_nav {
        display: none !important;
    }

    /* Show mobile navbar */
    .st-key-mobile_nav {
        display: block !important;
        width: 100%;
    }

    /* Hamburger button */
    .st-key-mobile_nav button {
        width: 100%;
        min-height: 46px;
        background: white !important;
        color: #173b5e !important;
        border: 1px solid #c9e2f2 !important;
        border-radius: 12px !important;
        font-size: 16px !important;
        font-weight: 600 !important;
    }

    .st-key-mobile_nav button:hover {
        background: #d9efff !important;
        border-color: #9bcce9 !important;
    }

    /* Dropdown navigation links */
    .st-key-mobile_nav [data-testid="stPageLink"] {
        width: 100%;
        margin-bottom: 5px;
    }

    .st-key-mobile_nav [data-testid="stPageLink"] a {
        width: 100%;
        min-width: 0;
        min-height: 44px;
        padding: 10px;
        font-size: 14px;
        border-radius: 10px;
        white-space: normal;
        text-align: center;
        box-sizing: border-box;
    }

    .st-key-mobile_nav [data-testid="stPageLink"] a:hover {
        transform: none;
    }

    /* Footer */
    .site-footer {
        margin-top: 40px;
        padding: 25px 15px;
    }

    .footer-content {
        flex-direction: column;
        text-align: center;
    }

    .footer-links {
        justify-content: center;
        gap: 15px;
    }
}

/* SMALL MOBILE */

@media (max-width: 380px) {

    .st-key-mobile_nav button {
        font-size: 14px !important;
    }

    .st-key-mobile_nav [data-testid="stPageLink"] a {
        font-size: 12px;
        padding: 9px 3px;
    }
}

/* =========================
   FOOTER
========================= */

.site-footer {
    width: 100%;
    margin-top: 80px;
    padding: 30px 7% 20px;
    background: #ffffff;
    border-top: 1px solid #dcecf3;
    box-sizing: border-box;
}

.footer-content {
    max-width: 1200px;
    margin: auto;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 20px;
}

.footer-brand {
    color: #173b5e;
    font-size: 19px;
    font-weight: 700;
    margin: 0;
}

.footer-description {
    color: #718096;
    font-size: 13px;
    margin-top: 7px;
}

.footer-links {
    display: flex;
    gap: 25px;
    flex-wrap: wrap;
}

.footer-links a {
    color: #526477;
    font-size: 14px;
    text-decoration: none;
    transition: color 0.3s ease;
}

.footer-links a:hover {
    color: #2463a6;
}

.footer-bottom {
    max-width: 1200px;
    margin: 25px auto 0;
    padding-top: 15px;
    border-top: 1px solid #edf2f5;
    text-align: center;
    color: #8995a3;
    font-size: 12px;
}
/* Fix mobile hamburger menu icon */
.st-key-mobile_nav [data-testid="stIconMaterial"] {
    display: none !important;
}

/* Style mobile menu button */
.st-key-mobile_nav button {
    width: 100% !important;
    min-height: 46px !important;
    background: white !important;
    color: #173b5e !important;
    border: 1px solid #c9e2f2 !important;
    border-radius: 12px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}

/* Keep menu button hidden on desktop */
@media (min-width: 651px) {
    .st-key-mobile_nav {
        display: none !important;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================
# DESKTOP NAVBAR
# =========================

with st.container(key="desktop_nav"):

    nav_cols = st.columns(6, gap="small")

    for col, (page, label) in zip(nav_cols, pages):
        with col:
            st.page_link(
                page,
                label=label,
                use_container_width=True
            )


# =========================
# MOBILE NAVBAR
# =========================

with st.container(key="mobile_nav"):

    with st.popover(
        "☰",
        use_container_width=True
    ):

        for page, label in pages:
            st.page_link(
                page,
                label=label,
                use_container_width=True
            )



pg.run()
