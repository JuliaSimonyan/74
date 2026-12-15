
import streamlit as st
import requests
from groq import Groq


# ==============================
# CONFIGURATION
# ==============================

MODEL_NAME = "openai/gpt-oss-20b"

TRANSLATION_URL = "https://api.mymemory.translated.net/get"


# ==============================
# GROQ CLIENT
# ==============================

@st.cache_resource
def get_groq_client():
    return Groq(
        api_key=st.secrets["GROQ_API_KEY"]
    )


# ==============================
# TEXT SPLITTING
# ==============================

def split_text(text, max_chars=450):
    """Split text into chunks without cutting words."""

    words = text.split()
    chunks = []
    current_chunk = ""

    for word in words:

        if len(word) > max_chars:

            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""

            for i in range(0, len(word), max_chars):
                chunks.append(word[i:i + max_chars])

            continue

        if len(current_chunk) + len(word) + 1 <= max_chars:

            current_chunk = (
                current_chunk + " " + word
            ).strip()

        else:

            if current_chunk:
                chunks.append(current_chunk)

            current_chunk = word

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


# ==============================
# TRANSLATION
# ==============================

def translate_text(text, source, target):

    chunks = split_text(text, max_chars=450)
    translated_chunks = []

    for chunk in chunks:

        response = requests.get(
            TRANSLATION_URL,
            params={
                "q": chunk,
                "langpair": f"{source}|{target}"
            },
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        if data.get("responseStatus") != 200:
            raise Exception(
                data.get(
                    "responseDetails",
                    "Translation failed."
                )
            )

        translated = data.get(
            "responseData", {}
        ).get("translatedText", "")

        if not translated:
            raise Exception("Empty translation received.")

        translated_chunks.append(translated)

    return "\n\n".join(translated_chunks)


def translate_to_english(text):
    return translate_text(text, "hy", "en")


def translate_to_armenian(text):
    return translate_text(text, "en", "hy")


# ==============================
# AI RESPONSE
# ==============================

def ask_ai(question):

    prompt = f"""
You are an expert educational assistant.

Your task is to answer the student's question accurately.

Instructions:
- Understand the question carefully.
- Explain concepts in simple English.
- Give clear, step-by-step explanations when necessary.
- Use examples when helpful.
- Keep answers educational and easy to understand.
- Preserve mathematical equations and scientific symbols.
- Use correct terminology.
- If the question is not related to education, answer politely.
- Do not mention translation.
- Do not include unnecessary introductions.

Student's question:

{question}

Answer:
"""

    client = get_groq_client()

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    answer = response.choices[0].message.content

    if not answer or not answer.strip():
        raise Exception("AI returned an empty answer.")

    return answer.strip()


# ==============================
# PAGE DESIGN
# ==============================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;500;600;700;800&display=swap');

html, body, [class*="st-"] {
    font-family: 'Noto Sans Armenian', sans-serif;
}

.stApp {
    background: linear-gradient(
        135deg,
        #eaf6ff,
        #f7fbff,
        #e7f4fc
    );
}

header, footer {
    visibility: hidden;
}

.ai-card {
    background: white;
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0 5px 25px rgba(40, 100, 150, 0.08);
    margin-bottom: 25px;
}

.ai-title {
    color: #1769aa;
    font-size: 32px;
    font-weight: 800;
    text-align: center;
}

.ai-description {
    color: #526b80;
    text-align: center;
    font-size: 17px;
    margin-bottom: 25px;
}

.stButton > button {
    background: #1976c9;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 25px;
    font-weight: 600;
    width: 100%;
}

.stButton > button:hover {
    background: #125b9c;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==============================
# PAGE CONTENT
# ==============================

st.markdown("""
<div class="ai-card">

    <div class="ai-title">
        Արհեստական բանականության օգնական
    </div>

    <div class="ai-description">
        Տուր քո դասերին վերաբերող ցանկացած հարց,
        և ստացիր պարզ ու հասկանալի բացատրություն։
    </div>

</div>
""", unsafe_allow_html=True)


question = st.text_area(
    "Գրիր քո հարցը",
    placeholder="Օրինակ՝ Ինչպե՞ս լուծել քառակուսային հավասարումը...",
    height=120
)


if st.button("Ուղարկել հարցը"):

    if question.strip():

        try:

            # STEP 1: Armenian -> English

            with st.spinner("Հարցը թարգմանվում է անգլերեն..."):

                english_question = translate_to_english(
                    question.strip()
                )


            # STEP 2: Ask Groq AI

            with st.spinner(
                "Արհեստական բանականությունը պատրաստում է պատասխանը..."
            ):

                english_answer = ask_ai(
                    english_question
                )


            # STEP 3: English -> Armenian

            with st.spinner("Պատասխանը թարգմանվում է հայերեն..."):

                armenian_answer = translate_to_armenian(
                    english_answer
                )


            # STEP 4: Display answer

            st.markdown(
                "### Արհեստական բանականության պատասխանը"
            )

            with st.container(border=True):
                st.markdown(armenian_answer)


        except requests.exceptions.Timeout:

            st.error(
                "Հարցման պատասխանը ուշանում է։ Փորձիր կրկին։"
            )

        except requests.exceptions.ConnectionError:

            st.error(
                "Չհաջողվեց միանալ թարգմանության ծառայությանը։ "
                "Ստուգիր ինտերնետային կապը։"
            )

        except requests.exceptions.HTTPError as e:

            st.error(f"Թարգմանության HTTP սխալ։ {e}")

        except Exception as e:

            error_message = str(e).lower()

            if "429" in error_message or "rate limit" in error_message:

                st.error(
                    "AI ծառայության հարցումների սահմանաչափը "
                    "լրացել է։ Փորձիր ավելի ուշ։"
                )

            elif "groq_api_key" in error_message:

                st.error(
                    "GROQ_API_KEY բանալին կարգավորված չէ։ "
                    "Ստուգիր Streamlit Secrets բաժինը։"
                )

            else:

                st.error(
                    f"Սխալ տեղի ունեցավ։ {e}"
                )

    else:

        st.warning("Խնդրում ենք նախ գրել հարցը։")
