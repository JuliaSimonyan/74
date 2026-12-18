import streamlit as st

# This page is loaded by main.py through st.navigation().
# Keep st.set_page_config(), st.navigation(), and pg.run() in main.py only.

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;500;600;700;800&display=swap');

:root {
    --blue: #245477;
    --blue-dark: #183f5b;
    --blue-soft: #d9efff;
    --bg: #eaf6ff;
    --paper: #ffffff;
    --ink: #29475b;
    --muted: #6f8798;
    --line: #dcebf5;
    --gold: #f0cf82;
}

.stApp {
    background: linear-gradient(135deg, #eaf6ff 0%, #f7fbff 55%, #e7f4fc 100%);
    color: var(--ink);
    font-family: 'Noto Sans Armenian', sans-serif;
}

.block-container,
[data-testid="stMainBlockContainer"] {
    max-width: 90% !important;
    width: 100% !important;
    padding-left: 0 !important;
    padding-right: 0 !important;
    padding-top: 1.6rem;
    padding-bottom: 2rem;
}

header, footer {
    visibility: hidden;
}

h1, h2, h3, h4, p, label, div {
    font-family: 'Noto Sans Armenian', sans-serif;
}

.hero {
    background: linear-gradient(115deg, #245477, #367fa9);
    color: white;
    border-radius: 26px;
    padding: 42px 38px;
    margin: 8px 0 28px;
    box-shadow: 0 12px 32px rgba(36,84,119,.14);
}
.hero-kicker {
    color: #f5d995;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.5px;
}
.hero h1 {
    color: white;
    font-size: clamp(30px, 4vw, 48px);
    line-height: 1.2;
    margin: 12px 0;
}
.hero p {
    color: #e5f2fa;
    font-size: 16px;
    max-width: 720px;
}
.hero-art {
    font-size: 76px;
    text-align: center;
    padding-top: 12px;
}
.section-title {
    color: #245477;
    font-size: 27px;
    font-weight: 800;
    margin: 28px 0 2px;
}
.section-subtitle {
    color: #71899a;
    margin: 0 0 16px;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,.94);
    border: 1px solid #dcebf5;
    border-radius: 18px;
    box-shadow: 0 7px 22px rgba(40,100,150,.07);
}
div.stButton > button, div.stDownloadButton > button {
    border-radius: 11px;
    border: 1px solid #b9d8eb;
    background: #f3faff;
    color: #245477;
    font-weight: 700;
}
div.stButton > button:hover, div.stDownloadButton > button:hover {
    border-color: #78bde2;
    background: #dff1fc;
    color: #183f5b;
}
div.stButton > button[kind="primary"] {
    background: #287fbd;
    color: white;
    border: 0;
}
div[data-testid="stTextInput"] input,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    border-radius: 11px;
    border-color: #cfe3f0;
}
div[data-testid="stProgress"] > div > div {
    background: #287fbd;
}
.pill {
    display: inline-block;
    background: #e7f3fb;
    color: #28658c;
    padding: 4px 10px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
}
.quiz-side {
    background: linear-gradient(145deg, #245477, #367fa9);
    border-radius: 18px;
    padding: 22px;
    color: white;
}
.quiz-side h3 { color: white; }
.quiz-side p { color: #e4f1f8; }
.footer {
    margin-top: 30px;
    padding: 26px 18px;
    text-align: center;
    background: #214b69;
    border-radius: 20px;
    color: #edf7fc;
}
.footer small { color: #c7deec; }
</style>
""", unsafe_allow_html=True)


def section_heading(title, subtitle):
    st.markdown(f'<div class="section-title">{title}</div><div class="section-subtitle">{subtitle}</div>', unsafe_allow_html=True)


# HERO
left, right = st.columns([1.45, 0.55], vertical_alignment="center")
with st.container():
    with left:
        st.markdown("""
        <div class="hero">
            <div class="hero-kicker">ՍՈՎՈՐԻՐ • ԿՐԿՆԻՐ • ՍՏՈՒԳԻՐ</div>
            <h1>Քո գիտելիքները՝ մեկ հարթակում</h1>
            <p>Գտիր պարզ բացատրություններ, օգտվիր ուսումնական նյութերից, պատրաստվիր քննություններին և ստուգիր գիտելիքներդ թեմատիկ թեստերով։</p>
        </div>
        """, unsafe_allow_html=True)
    with right:
        st.markdown('<div class="hero-art">', unsafe_allow_html=True)
        st.image(
            "https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&w=900&q=85",
            use_container_width=True,
        )
        st.markdown('</div>', unsafe_allow_html=True)

# SUBJECTS
section_heading("Ուսումնական բաժիններ", "Ընտրիր առարկան և գտիր քեզ անհրաժեշտ թեման։")

subject_cols = st.columns(3)

subjects = [
    (
        "Հայոց պատմություն",
        "Պատմական իրադարձություններ, հասկացություններ և կարևոր թեմաների պարզ բացատրություններ։",
        "Ուսումնական նյութեր",
        "https://images.unsplash.com/photo-1461360370896-922624d12aa1?auto=format&fit=crop&w=900&q=85"
    ),
    (
        "Մաթեմատիկա",
        "Բանաձևեր, քայլ առ քայլ լուծումներ և օրինակներ։",
        "Տեսություն և վարժություններ",
        "https://images.unsplash.com/photo-1509228468518-180dd4864904?auto=format&fit=crop&w=900&q=85"
    ),
    (
        "Հայոց լեզու",
        "Քերականական կանոններ, օրինակներ և նախադասությունների վերլուծություն։",
        "Կանոններ և առաջադրանքներ",
        "https://www.levontravel.am/wp-content/uploads/2024/01/Armenian-letters.jpg"
    )
]

for col, (title, description, tag, image_url) in zip(subject_cols, subjects):
    with col:
        with st.container(border=True):
            st.image(image_url, use_container_width=True)
            st.markdown(f"### {title}")
            st.write(description)
            st.markdown(
                f'<span class="pill">{tag}</span>',
                unsafe_allow_html=True
            )
# MATERIALS
section_heading("Ուսումնական նյութեր", "Կարճ բացատրություններ՝ կրկնելու և ինքնուրույն սովորելու համար։")
materials = [
    {
        "subject": "Հայոց պատմություն",
        "key": "history",
        "title": "Հայկական հարցը",
        "description": "Հայերի իրավունքների պաշտպանության խնդիրը միջազգային քննարկման առարկա դարձավ 19-րդ դարի վերջին։ 1878 թվականի Բեռլինի վեհաժողովը կարևոր փուլ էր Հայկական հարցի ձևավորման և միջազգային դիվանագիտության մեջ։",
        "detail_title": "Հիշիր հիմնականը",
        "details": [
            "Հայկական հարցը կապված էր Օսմանյան կայսրության հայ բնակչության անվտանգության, իրավունքների և բարեփոխումների պահանջի հետ։",
            "Բեռլինի վեհաժողովից հետո հարցը ներառվեց միջազգային դիվանագիտության օրակարգում։",
            "Կրկնիր՝ ի՞նչ թվականին է տեղի ունեցել Բեռլինի վեհաժողովը։",
        ],
        "search": "հայկական հարց բեռլինի վեհաժողով",
    },
    {
        "subject": "Հայոց պատմություն",
        "key": "history",
        "title": "Հայ ազգային-ազատագրական շարժում և ֆիդայիներ",
        "description": "Ֆիդայական շարժումը ձևավորվեց հայ բնակչությանը պաշտպանելու և ազգային իրավունքների համար պայքարելու նպատակով։",
        "detail_title": "Հիմնական գաղափարներ",
        "details": [
            "Ֆիդայիները մասնակցում էին ինքնապաշտպանական և ազատագրական պայքարին։",
            "Հայտնի գործիչներից էին Աղբյուր Սերոբը, Անդրանիկ Օզանյանը, Գևորգ Չավուշը և Սոսե Մայրիկը։",
            "Նրանց գործունեությունը հայ ազգային-ազատագրական շարժման կարևոր մասն էր։",
        ],
        "search": "ֆիդայիներ հայ ազգային ազատագրական շարժում",
    },
    {
        "subject": "Մաթեմատիկա",
        "key": "math",
        "title": "Քառակուսային հավասարումներ",
        "description": "Քառակուսային հավասարման ընդհանուր տեսքն է՝ ax² + bx + c = 0, որտեղ a ≠ 0։",
        "detail_title": "Տարբերիչ և արմատներ",
        "details": [
            "Տարբերիչը՝ D = b² − 4ac։ Եթե D > 0՝ հավասարումն ունի երկու իրական արմատ, եթե D = 0՝ մեկ կրկնակի իրական արմատ, իսկ եթե D < 0՝ իրական արմատներ չունի։",
            "Արմատների բանաձևը՝ x₁,₂ = (−b ± √D) / 2a։",
            "Օրինակ՝ x² − 5x + 6 = 0։ D = 25 − 24 = 1, հետևաբար x₁ = 3, x₂ = 2։",
            "Վիետի թեորեմ՝ x₁ + x₂ = −b/a, x₁ · x₂ = c/a։",
        ],
        "search": "մաթեմատիկա քառակուսային հավասարում տարբերիչ դիսկրիմինանտ",
    },
    {
        "subject": "Հայոց լեզու",
        "key": "armenian",
        "title": "Բարդ ստորադասական նախադասություն",
        "description": "Այն կազմված է գլխավոր և ստորադաս նախադասություններից․ ստորադասը քերականորեն կախված է գլխավորից։",
        "detail_title": "Օրինակ",
        "details": [
            "«Ես գիտեմ, որ նա լավ է սովորում»։",
            "«Ես գիտեմ»՝ գլխավոր նախադասություն, «որ նա լավ է սովորում»՝ ստորադաս նախադասություն։",
            "Գլխավոր և ստորադաս նախադասությունները սովորաբար բաժանվում են ստորակետով։",
        ],
        "search": "հայոց լեզու բարդ ստորադասական նախադասություն",
    },
]

filter_col, search_col = st.columns([1, 2])
with filter_col:
    subject_filter = st.selectbox(
        "Առարկա",
        ["Բոլոր առարկաները", "Հայոց պատմություն", "Մաթեմատիկա", "Հայոց լեզու"],
        key="materials_subject_filter",
    )
with search_col:
    search_query = st.text_input("Որոնել թեմա կամ առարկա", placeholder="Գրիր որոնվող թեման…")

filtered_materials = []
for item in materials:
    subject_match = subject_filter == "Բոլոր առարկաները" or item["subject"] == subject_filter
    text_to_search = (item["title"] + " " + item["description"] + " " + item["search"]).casefold()
    query_match = search_query.casefold().strip() in text_to_search
    if subject_match and query_match:
        filtered_materials.append(item)

if not filtered_materials:
    st.info("Այս որոնմամբ նյութ չգտնվեց։ Փորձիր այլ բառ։")
else:
   
    for item in filtered_materials:
        with st.container(border=True):
            title_col, button_col = st.columns([4.5, 1], vertical_alignment="center")
          
            with title_col:
                st.markdown(f"### {item['title']}")
                st.write(item["description"])
                st.markdown(f'<span class="pill">{item["subject"]}</span>', unsafe_allow_html=True)
            with button_col:
                st.write("")
                st.write("")
                st.button(
                    "Կարդալ ավելին",
                    key=f"read_{item['key']}_{item['title']}",
                    on_click=lambda title=item["title"]: st.session_state.update({f"show_{title}": not st.session_state.get(f"show_{title}", False)}),
                )
            if st.session_state.get(f"show_{item['title']}", False):
                st.markdown(f"**{item['detail_title']}**")
                for detail in item["details"]:
                    st.write("• " + detail)

# QUIZ
section_heading("Գիտելիքների ստուգում", "Պատասխանիր հարցերին և տես արդյունքդ։")
questions = [
    {"q": "Ո՞ր թվականին է տեղի ունեցել Բեռլինի վեհաժողովը։", "a": ["1878 թ.", "1895 թ.", "1918 թ."], "c": 0, "why": "Բեռլինի վեհաժողովը տեղի է ունեցել 1878 թվականին։"},
    {"q": "Ի՞նչ է նշանակում «ֆիդայի» բառը ներկայացված նյութում։", "a": ["Ուսուցիչ", "Անձնազոհ", "Դիվանագետ"], "c": 1, "why": "Նյութում ֆիդայի բառը բացատրվում է որպես «անձնազոհ»։"},
    {"q": "Ո՞րն է քառակուսային հավասարման ընդհանուր տեսքը։", "a": ["ax + b = 0", "ax² + bx + c = 0", "a + b + c = 0"], "c": 1, "why": "Քառակուսային հավասարման ընդհանուր տեսքն է ax² + bx + c = 0, որտեղ a ≠ 0։"},
    {"q": "Ինչի՞ է հավասար տարբերիչը։", "a": ["D = b² − 4ac", "D = b² + 4ac", "D = 2a + b"], "c": 0, "why": "Տարբերիչի բանաձևն է D = b² − 4ac։"},
    {"q": "Բարդ ստորադասական նախադասությունն ի՞նչ բաղադրիչներ ունի։", "a": ["Միայն ստորադաս", "Գլխավոր և ստորադաս", "Երկու գլխավոր"], "c": 1, "why": "Այն կազմված է գլխավոր և ստորադաս նախադասություններից։"},
    {"q": "Ո՞ր նշանն է սովորաբար բաժանում գլխավոր և ստորադաս նախադասությունները։", "a": ["Բութ", "Երկակետ", "Ստորակետ"], "c": 2, "why": "Գլխավոր և ստորադաս նախադասությունները սովորաբար բաժանվում են ստորակետով։"},
]

if "lp_quiz_index" not in st.session_state:
    st.session_state.lp_quiz_index = 0
    st.session_state.lp_quiz_score = 0
    st.session_state.lp_quiz_answered = False
    st.session_state.lp_quiz_choice = None
    st.session_state.lp_quiz_finished = False

q_index = st.session_state.lp_quiz_index
q_score = st.session_state.lp_quiz_score
q = questions[q_index]

quiz_info, quiz_main = st.columns([0.8, 1.2], gap="large")
with quiz_info:
    st.html("""
    <div class="quiz-side">
        <h3>Փոքրիկ թեստ</h3>
        <p>Թեստը ներառում է պատմության, մաթեմատիկայի և հայոց լեզվի հարցեր։ Ընտրիր ճիշտ պատասխանը, ապա ստուգիր արդյունքդ։</p>
    </div>
    """)
    st.metric("Հարցերի քանակը", len(questions))
    st.metric("Ճիշտ պատասխաններ", q_score)

with quiz_main:
    with st.container(border=True):
        st.progress((q_index + (1 if st.session_state.lp_quiz_answered else 0)) / len(questions))
        if st.session_state.lp_quiz_finished:
            st.subheader("Թեստն ավարտված է ")
            st.write(f"Դու ճիշտ պատասխանեցիր {q_score} հարցի՝ {len(questions)}-ից։ Կարող ես կրկնել թեստը և բարելավել արդյունքդ։")
            if st.button("Կրկնել թեստը", type="primary", key="lp_quiz_restart_finished"):
                st.session_state.lp_quiz_index = 0
                st.session_state.lp_quiz_score = 0
                st.session_state.lp_quiz_answered = False
                st.session_state.lp_quiz_choice = None
                st.session_state.lp_quiz_finished = False
                st.rerun()
        else:
            st.markdown(f"**Հարց {q_index + 1}. {q['q']}**")
            choice = st.radio(
                "Ընտրիր մեկ պատասխան",
                q["a"],
                index=None if st.session_state.lp_quiz_choice is None else st.session_state.lp_quiz_choice,
                disabled=st.session_state.lp_quiz_answered,
                key=f"lp_quiz_radio_{q_index}",
                label_visibility="collapsed",
            )
            if not st.session_state.lp_quiz_answered:
                if st.button("Ստուգել", type="primary", key=f"lp_check_{q_index}"):
                    if choice is None:
                        st.warning("Նախ ընտրիր մեկ պատասխան։")
                    else:
                        st.session_state.lp_quiz_choice = q["a"].index(choice)
                        st.session_state.lp_quiz_answered = True
                        if st.session_state.lp_quiz_choice == q["c"]:
                            st.session_state.lp_quiz_score += 1
                        st.rerun()
            else:
                is_correct = st.session_state.lp_quiz_choice == q["c"]
                if is_correct:
                    st.success("Ճիշտ է։ " + q["why"])
                else:
                    st.info("Փորձիր հիշել։ " + q["why"])
                if q_index < len(questions) - 1:
                    if st.button("Հաջորդ հարցը →", type="primary", key=f"lp_next_{q_index}"):
                        st.session_state.lp_quiz_index += 1
                        st.session_state.lp_quiz_answered = False
                        st.session_state.lp_quiz_choice = None
                        st.rerun()
                else:
                    if st.button("Տեսնել արդյունքը", type="primary", key="lp_quiz_finish"):
                        st.session_state.lp_quiz_finished = True
                        st.rerun()

# EXAM PREPARATION
section_heading("Քննություններին պատրաստվել", "Կազմակերպիր կրկնությունդ և պատրաստվիր քայլ առ քայլ։")

exam_cols = st.columns(3)

exam_items = [
    (
        "📚",
        "Թեմաների կրկնություն",
        "Բաժանիր նյութը փոքր թեմաների և կրկնիր հերթականությամբ։",
        "https://images.unsplash.com/photo-1456324504439-367cee3b3c32?auto=format&fit=crop&w=900&q=85"
    ),
    (
        "✍️",
        "Ինքնաստուգում",
        "Ամեն թեմայից հետո լուծիր թեստ և նշիր, թե ինչն է պետք կրկնել։",
        "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?auto=format&fit=crop&w=900&q=85"
    ),
    (
        "📅",
        "Պատրաստման պլան",
        "Սահմանիր նպատակ, ժամանակացույց և փոքր ամենօրյա առաջադրանքներ։",
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRQ_RbgKCPYcCYvA5Vh0r4gZfgtemG_V42btytkR_NxyWvCCi8RKJlSnGf7&s=10"
    )
]

for col, (icon, title, desc, image_url) in zip(exam_cols, exam_items):
    with col:
        with st.container(border=True):
            st.image(image_url, use_container_width=True)
            st.markdown(f"### {icon} {title}")
            st.write(desc)


# PROJECTS

# PROJECTS
section_heading("Նախագծային աշխատանքներ", "Գաղափարներ և նյութեր՝ նախագծեր պատրաստելու համար։")

project_cols = st.columns(2)

projects = [
    (
        "🔍",
        "Հետազոտական աշխատանք",
        "Սահմանիր թեման, ձևակերպիր հետազոտական հարցը, հավաքիր վստահելի տեղեկություններ և ներկայացրու եզրակացությունը։",
        "https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?auto=format&fit=crop&w=1000&q=85"
    ),
    (
        "🎨",
        "Ստեղծագործական նախագիծ",
        "Ներկայացրու գաղափարդ պաստառի, սահիկաշարի, տեսանյութի կամ այլ ստեղծագործական ձևաչափով։",
        "https://images.unsplash.com/photo-1513364776144-60967b0f800f?auto=format&fit=crop&w=1000&q=85"
    ),
]

for col, (icon, title, desc, image_url) in zip(project_cols, projects):
    with col:
        with st.container(border=True):
            st.image(image_url, use_container_width=True)
            st.markdown(f"### {icon} {title}")
            st.write(desc)



