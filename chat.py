
import streamlit as st
import sqlite3
from pathlib import Path
import html

st.set_page_config(page_title="Մեր զրուցարանը", page_icon="☁️", layout="wide")

DB_PATH = Path(__file__).with_name("chat.db")
MAX_MESSAGE_LENGTH = 1000
MAX_MESSAGES = 100

if not st.session_state.get("logged_in", False):
    st.warning("Խնդրում ենք նախ մուտք գործել։")
    st.stop()

username = st.session_state.get("user_email", "").strip().lower()

if not username:
    st.error("Օգտատիրոջ տվյալները հասանելի չեն։")
    st.stop()


def get_connection():
    return sqlite3.connect(DB_PATH, timeout=15)


def init_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


def save_message(username, message):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO messages (username, message) VALUES (?, ?)",
            (username, message)
        )
        conn.commit()


def get_messages():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT id, username, message, created_at
            FROM messages
            ORDER BY id DESC
            LIMIT ?
        """, (MAX_MESSAGES,)).fetchall()

    return list(reversed(rows))


init_database()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;500;600;700;800&display=swap');

:root {
    --background: #eaf8fc;
    --white: #ffffff;
    --primary: #2463a6;
    --dark-blue: #173b5e;
    --text: #405c70;
    --muted: #71879a;
    --border: #dcecf3;
    --soft-blue: #e5f5fc;
}
.st-emotion-cache-19gneq7{
display:none !important;
}
html, body, [class*="css"] {
    font-family: 'Noto Sans Armenian', sans-serif;
}

.stApp {
    background: var(--background);
    color: var(--text);
}

header, [data-testid="stHeader"] {
    display: none;
}

[data-testid="stToolbar"] {
    display: none;
}


.chat-header {
    display: flex;
    align-items: center;
    gap: 18px;
    padding: 22px 28px;
    background: white;
    border: 1px solid var(--border);
    border-radius: 22px;
    box-shadow: 0 8px 30px rgba(50,90,120,.06);
    margin-bottom: 20px;
}

.avatar {
    width: 58px;
    height: 58px;
    min-width: 58px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--soft-blue);
    border-radius: 18px;
    font-size: 28px;
}

.chat-title {
    color: var(--dark-blue);
    font-size: 23px;
    font-weight: 800;
}
/* Keep navigation visible and remove the white header background */
header {
    visibility: visible !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

/* Hide Streamlit's toolbar controls */
[data-testid="stToolbar"] {
    visibility: hidden !important;
}

/* Keep navigation menu visible */
[data-testid="stAppViewContainer"] {
    background: #eaf8fc;
}

/* Prevent content from being covered */
[data-testid="stMainBlockContainer"] {
    padding-top: 1rem !important;
}
.chat-status {
    color: var(--muted);
    font-size: 13px;
    margin-top: 6px;
}

.status-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #55b99b;
    margin-right: 6px;
}

.chat-panel {
    background: rgba(255,255,255,.75);
    border: 1px solid var(--border);
    border-radius: 22px;
    padding: 18px 22px;
    box-shadow: 0 5px 20px rgba(50,90,120,.04);
}

.chat-heading {
    text-align: center;
    color: var(--dark-blue);
    font-size: 17px;
    font-weight: 800;
    margin-bottom: 5px;
}

.chat-subtitle {
    text-align: center;
    color: var(--muted);
    font-size: 12px;
    margin-bottom: 17px;
}

.chat-scroll {
    height: 440px;
    overflow-y: auto;
    overflow-x: hidden;
    padding: 15px 12px;
    background: #f5fbfd;
    border: 1px solid #e2eff5;
    border-radius: 17px;
    display: flex;
    flex-direction: column;
    gap: 13px;
    scrollbar-width: thin;
    scrollbar-color: #b9d9e8 transparent;
}

.chat-scroll::-webkit-scrollbar {
    width: 7px;
}

.chat-scroll::-webkit-scrollbar-thumb {
    background: #b9d9e8;
    border-radius: 10px;
}

.message-row {
    display: flex;
    width: 100%;
}

.message-row.mine {
    justify-content: flex-end;
}

.message-row.other {
    justify-content: flex-start;
}

.message-content {
    width: stretch;
    max-width: min(75%, 650px);
    min-width: 45px;
    padding: 11px 15px;
    border-radius: 17px;
    overflow-wrap: anywhere;
    word-break: normal;
    box-shadow: 0 3px 12px rgba(50,90,120,.04);
}

.message-row.mine .message-content {
    background: #2463a6;
    color: white;
    border-bottom-right-radius: 5px;
}

.message-row.other .message-content {
    background: white;
    color: #405c70;
    border: 1px solid #e2eff5;
    border-bottom-left-radius: 5px;
}

.message-sender {
    font-size: 11px;
    font-weight: 700;
    margin-bottom: 5px;
    opacity: .8;
}

.message-text {
    font-size: 14px;
    line-height: 1.7;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
}

.message-time {
    font-size: 10px;
    margin-top: 6px;
    opacity: .7;
    text-align: right;
}

.empty-chat {
    min-height: 350px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    color: var(--muted);
}

.empty-icon {
    font-size: 42px;
    margin-bottom: 12px;
}

.empty-title {
    color: var(--dark-blue);
    font-size: 17px;
    font-weight: 700;
}

.empty-description {
    font-size: 13px;
    margin-top: 8px;
}

div[data-testid="stChatInput"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 17px;
    box-shadow: 0 5px 20px rgba(50,90,120,.05);
    margin-top: 12px;
}

div[data-testid="stChatInput"] textarea {
    color: var(--text);
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #91a7b6;
}

.chat-footer {
    text-align: center;
    padding: 17px 10px;
    color: var(--muted);
    font-size: 12px;
}

@media(max-width: 650px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
        padding-top: 1rem;
    }

    .chat-header {
        padding: 16px;
        gap: 12px;
    }

    .avatar {
        width: 48px;
        height: 48px;
        min-width: 48px;
        font-size: 23px;
    }

    .chat-title {
        font-size: 18px;
    }

    .chat-panel {
        padding: 12px;
    }

    .chat-scroll {
        height: 420px;
        padding: 12px 8px;
    }

    .message-content {
        max-width: 88%;
    }
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="chat-header">
    <div class="avatar">☁️</div>
    <div>
        <div class="chat-title">Մեր զրուցարանը</div>
        <div class="chat-status">
            <span class="status-dot"></span>
            Կիսվի՛ր մտքերով և շփվի՛ր ընկերներիդ հետ
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


@st.fragment(run_every="3s")
def chat_room(current_username):

    st.markdown("""
    <div class="chat-panel">
        <div class="chat-heading">✧ ՀԱՂՈՐԴԱԳՐՈՒԹՅՈՒՆՆԵՐ ✧</div>
        <div class="chat-subtitle">
            Քո մտքերն այստեղ կարող են դառնալ նոր ծանոթություններ։
        </div>
    """, unsafe_allow_html=True)

    try:
        messages = get_messages()

        message_html = ""

        for message_id, sender, content, created_at in messages:

            is_mine = sender == current_username

            safe_sender = html.escape(sender.split("@")[0])
            safe_content = html.escape(content)
            safe_time = html.escape(created_at[11:16] if created_at else "")

            css_class = "mine" if is_mine else "other"
            display_name = "Դու" if is_mine else safe_sender

            message_html += f"""
            <div class="message-row {css_class}">
                <div class="message-content">
                    <div class="message-sender">{display_name}</div>
                    <div class="message-text">{safe_content}</div>
                    <div class="message-time">{safe_time}</div>
                </div>
            </div>
            """

        if not messages:
            message_html = """
            <div class="empty-chat">
                <div class="empty-icon">💬</div>
                <div class="empty-title">Զրուցարանը դեռ դատարկ է</div>
                <div class="empty-description">
                    Սկսի՛ր զրույցը՝ ուղարկելով առաջին հաղորդագրությունը։
                </div>
            </div>
            """

        st.html(f"""
        <div class="chat-scroll" id="chat-scroll">
            {message_html}
        </div>
        <script>
        const chat = document.getElementById("chat-scroll");
        if (chat) {{
            chat.scrollTop = chat.scrollHeight;
        }}
        </script>
        """)

    except sqlite3.Error:
        st.error("Չհաջողվեց բեռնել հաղորդագրությունները։")
        return

    st.markdown("</div>", unsafe_allow_html=True)

    prompt = st.chat_input(
        "Գրիր հաղորդագրություն...",
        max_chars=MAX_MESSAGE_LENGTH,
        key="shared_chat_input"
    )

    if prompt is not None:
        cleaned_message = prompt.strip()

        if cleaned_message:
            try:
                save_message(current_username, cleaned_message)
                st.rerun(scope="fragment")
            except sqlite3.Error:
                st.error("Հաղորդագրությունը չուղարկվեց։ Փորձիր կրկին։")


chat_room(username)

