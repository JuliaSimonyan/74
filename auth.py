
import sqlite3
import hashlib
import os
import re
from datetime import datetime, timedelta

DB_NAME = "streamed_users.db"


# -----------------------------
# DATABASE INITIALIZATION
# -----------------------------

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            surname TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            password_salt TEXT NOT NULL,
            subjects TEXT NOT NULL,
            community TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# -----------------------------
# PASSWORD HASHING
# -----------------------------

def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(16).hex()

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        310000
    ).hex()

    return password_hash, salt


# -----------------------------
# REGISTRATION
# -----------------------------

def register_user(name, surname, email, password,
                  subjects, community):

    email = email.strip().lower()

    if not re.match(r"^[a-zA-Z0-9._%+-]+@gmail\.com$", email):
        return False, "Մուտքագրեք վավեր Gmail հասցե։"

    if len(password) < 8:
        return False, "Գաղտնաբառը պետք է լինի առնվազն 8 նիշ։"

    if not any(c.isupper() for c in password):
        return False, "Գաղտնաբառը պետք է պարունակի մեծատառ։"

    if not any(c.isdigit() for c in password):
        return False, "Գաղտնաբառը պետք է պարունակի թիվ։"

    password_hash, salt = hash_password(password)

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO users (
                name, surname, email,
                password_hash, password_salt,
                subjects, community, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            name.strip(),
            surname.strip(),
            email,
            password_hash,
            salt,
            ",".join(subjects),
            community.strip(),
            datetime.now().isoformat()
        ))

        conn.commit()
        conn.close()

        return True, "Գրանցումը հաջողվեց։"

    except sqlite3.IntegrityError:
        return False, "Այս Gmail հասցեն արդեն գրանցված է։"


# -----------------------------
# LOGIN
# -----------------------------

def login_user(email, password):

    email = email.strip().lower()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    conn.close()

    if not user:
        return False, None

    stored_hash = user[4]
    salt = user[5]

    entered_hash, _ = hash_password(password, salt)

    if entered_hash != stored_hash:
        return False, None

    return True, {
        "id": user[0],
        "name": user[1],
        "surname": user[2],
        "email": user[3],
        "subjects": user[6].split(","),
        "community": user[7]
    }


# -----------------------------
# CHECK REGISTRATION
# -----------------------------

def user_exists(email):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM users WHERE email = ?",
        (email.strip().lower(),)
    )

    result = cursor.fetchone()
    conn.close()

    return result is not None


# Initialize database
init_db()
