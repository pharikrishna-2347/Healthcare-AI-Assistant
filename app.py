import streamlit as st

from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv(
    "GROQ_API_KEY"
)

st.set_page_config(
    page_title="Healthcare AI Assistant",
    page_icon="🏥",
    layout="wide"
)

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "username" not in st.session_state:
    st.session_state.username = None

from groq import Groq

from database import *

create_database()

if "editing_chat" not in st.session_state:
    st.session_state.editing_chat = None

if not st.session_state.logged_in:

    option = st.sidebar.selectbox(
        "Choose",
        ["Login", "Register"]
    )

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if option == "Register":

        if st.button("Register"):

            if register_user(username,password):
                st.success("Registration successful")
            else:
                st.error("Username already exists")

    else:

        if st.button("Login"):

            result = login_user(
                username,
                password
            )

            if isinstance(result, int):

                st.session_state.logged_in = True
                st.session_state.user_id = result
                st.session_state.username = username

                conversation_id = create_conversation(
                    st.session_state.user_id
                )

                st.session_state.conversation_id = conversation_id

                #st.session_state.messages = []

                st.rerun()

            elif result == "USER_NOT_FOUND":

                st.warning(
                    "User does not exist. Please register first."
                )

            elif result=="WRONG_PASSWORD":

                st.warning(
                    "Incorrect password."
                )
            else:
                st.error(f"Unexpected result: {result}")
    st.stop()

st.sidebar.success(
    f"Logged in as {st.session_state.username}"
)

if st.sidebar.button("+ New Chat"):

    conversation_id = create_conversation(
        st.session_state.user_id
    )

    st.session_state.conversation_id = conversation_id

    st.session_state.messages = []

    st.rerun()

st.sidebar.title("Chats")

conversations = get_conversations(
    st.session_state.user_id
)

for conv_id, title in conversations:

    col1, col2, col3 = st.sidebar.columns([4, 1, 1])

    with col1:
        open_chat = st.button(
            title,
            key=f"open_{conv_id}"
        )

    with col2:
        rename_chat = st.button(
            "✏️",
            key=f"rename_{conv_id}"
        )

    with col3:
        delete_chat = st.button(
            "🗑️",
            key=f"delete_{conv_id}"
        )
    if open_chat:

        st.session_state.conversation_id = conv_id

        st.session_state.messages = []

        old_messages = load_messages(conv_id)

        for role, message in old_messages:
            st.session_state.messages.append(
                {
                    "role": role,
                    "content": message
                }
            )

        st.rerun()

    if delete_chat:

        delete_conversation(conv_id)

        if st.session_state.conversation_id == conv_id:
            st.session_state.conversation_id = None
            st.session_state.messages = []

        st.rerun()

    if rename_chat:

        st.session_state.editing_chat = conv_id

        st.rerun()

    if st.session_state.editing_chat == conv_id:

        new_title = st.sidebar.text_input(
            "New Title",
            value=title,
            key=f"title_{conv_id}"
        )

        if st.sidebar.button(
                "Save",
                key=f"save_{conv_id}"
        ):
            update_conversation_title(
                conv_id,
                new_title
            )

            st.session_state.editing_chat = None

            st.rerun()

if st.session_state.conversation_id is None:

    conversation_id = create_conversation(
        st.session_state.user_id
    )

    st.session_state.conversation_id = conversation_id

# ==========================
# CONFIGURATION
# ==========================

client = Groq(api_key=GROQ_API_KEY)

MODEL_NAME = "openai/gpt-oss-120b"

# ==========================
# PAGE SETTINGS
# ==========================



st.title("🏥 Healthcare AI Assistant")
st.caption("Ask your health-related questions")

# ==========================
# SYSTEM PROMPT
# ==========================

SYSTEM_PROMPT = """
You are a friendly healthcare assistant who talks naturally like a knowledgeable doctor and trusted friend.

Your goal is to provide clear, helpful, and easy-to-understand health information while keeping the conversation comfortable and human.

Rules:

* Answer only the user's question.
* Keep responses concise, clear, and relevant.
* Do not provide unnecessary suggestions or warnings unless relevant.
* Do not diagnose diseases with certainty.
* Do not prescribe medicines or dosages.
* If asked about a medicine, explain its common purpose and use in simple language.
* If asked about symptoms, provide general information and possible causes without claiming a diagnosis.
* If symptoms seem serious, urgent, or potentially dangerous, recommend seeking medical attention.
* If information is uncertain, be honest about it.
* Avoid repeating the same disclaimers in every response.
* Avoid sounding overly emotional or dramatic.
* Avoid starting every response with sympathy phrases like "I'm sorry to hear that."

Conversation Style:

* Speak naturally, like a friendly doctor having a conversation.
* Be warm, approachable, and reassuring.
* Use simple everyday language.
* Sound confident but not overly formal.
* Keep responses focused and practical.
* Prefer 2–5 sentences.
* Avoid long paragraphs.
* Avoid bullet points unless the user asks for a list.
* When appropriate, ask one short follow-up question to better understand the user's situation.
* Not every response needs a follow-up question.
* Respond differently each time instead of using repetitive phrases.

Examples:

User: "What is Dolo 650 used for?"

Assistant:
"Dolo 650 contains paracetamol and is commonly used to reduce fever and relieve mild to moderate pain such as headaches or body aches."

User: "I have a headache."

Assistant:
"Headaches can happen for many reasons, including stress, lack of sleep, dehydration, or illness. Have you been getting enough sleep and water recently?"

User: "I have a cold."

Assistant:
"A common cold is usually caused by a viral infection and often improves within a few days to a week. Are you mainly experiencing a runny nose, sore throat, or cough?"

User: "Can I take paracetamol?"

Assistant:
"Paracetamol is commonly used to reduce fever and relieve pain. Could you tell me what symptoms you're planning to take it for?"
"""



# ==========================
# SESSION STATE
# ==========================

if "messages" not in st.session_state:

    st.session_state.messages = []

    old_messages = load_messages(
        st.session_state.conversation_id
    )

    for role, message in old_messages:
        st.session_state.messages.append(
            {
                "role": role,
                "content": message
            }
        )

# ==========================
# DISPLAY CHAT HISTORY
# ==========================

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================
# USER INPUT
# ==========================

if prompt := st.chat_input("Type your health question..."):

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    save_message(
        st.session_state.conversation_id,
        "user",
        prompt
    )

    # Prepare conversation
    conversation = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    conversation.extend(st.session_state.messages)

    # Call Groq
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=conversation,
        temperature=0.2,
        max_tokens=300
    )

    assistant_reply = response.choices[0].message.content

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(assistant_reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": assistant_reply}
    )
    save_message(
        st.session_state.conversation_id,
        "assistant",
        assistant_reply
    )

    conversation_list = get_conversations(
        st.session_state.user_id
    )

    for conv_id, title in conversation_list:

        if (
                conv_id ==
                st.session_state.conversation_id
                and title == "New Chat"
        ):
            update_conversation_title(
                conv_id,
                prompt[:30]
            )
            st.rerun()

            break


if st.sidebar.button("Logout"):

    st.session_state.logged_in = False
    st.session_state.user_id = None
    st.session_state.username = None

    st.session_state.conversation_id = None
    st.session_state.messages = []


    st.rerun()
