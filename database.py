import sqlite3



def create_database():
    conn = sqlite3.connect("healthcare_chat.db")

    cursor = conn.cursor()

    # Existing chats table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chats(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        conversation_id INTEGER NOT NULL,
        role TEXT NOT NULL,
        message TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # New users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS conversations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        title TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_message(conversation_id, role, message):

    conn = sqlite3.connect("healthcare_chat.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chats(conversation_id, role, message)
        VALUES (?, ?, ?)
        """,
        (conversation_id, role, message)
    )

    conn.commit()
    conn.close()

def load_messages(conversation_id):

    conn = sqlite3.connect("healthcare_chat.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT role, message
        FROM chats
        WHERE conversation_id = ?
        ORDER BY id
        """,
        (conversation_id,)
    )

    messages = cursor.fetchall()

    conn.close()

    return messages

import bcrypt

def register_user(username, password):

    conn = sqlite3.connect("healthcare_chat.db")
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    try:
        cursor.execute(
            """
            INSERT INTO users(username,password)
            VALUES(?,?)
            """,
            (username, hashed_password)
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def login_user(username, password):

    conn = sqlite3.connect("healthcare_chat.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id,password
        FROM users
        WHERE username=?
        """,
        (username,)
    )

    user = cursor.fetchone()

    conn.close()

    if user is None:
        return "USER_NOT_FOUND"

    user_id = user[0]
    stored_password = user[1]

    if bcrypt.checkpw(
        password.encode(),
        stored_password
    ):
        return user_id

    return "WRONG_PASSWORD"

def create_conversation(user_id):

    conn = sqlite3.connect("healthcare_chat.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO conversations(user_id,title)
        VALUES(?,?)
        """,
        (user_id, "New Chat")
    )

    conn.commit()

    conversation_id = cursor.lastrowid

    conn.close()

    return conversation_id


def get_conversations(user_id):

    conn = sqlite3.connect("healthcare_chat.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id,title
        FROM conversations
        WHERE user_id=?
        ORDER BY id DESC
        """,
        (user_id,)
    )

    conversations = cursor.fetchall()

    conn.close()

    return conversations


def update_conversation_title(
        conversation_id,
        title
):

    conn = sqlite3.connect(
        "healthcare_chat.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE conversations
        SET title = ?
        WHERE id = ?
        """,
        (title, conversation_id)
    )

    conn.commit()
    conn.close()


def delete_conversation(conversation_id):

    conn = sqlite3.connect("healthcare_chat.db")
    cursor = conn.cursor()

    # Delete all messages in that conversation
    cursor.execute(
        """
        DELETE FROM chats
        WHERE conversation_id = ?
        """,
        (conversation_id,)
    )

    # Delete conversation itself
    cursor.execute(
        """
        DELETE FROM conversations
        WHERE id = ?
        """,
        (conversation_id,)
    )

    conn.commit()
    conn.close()
