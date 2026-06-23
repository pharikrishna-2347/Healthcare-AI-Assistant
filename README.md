# 🏥 Healthcare AI Assistant

An AI-powered healthcare chatbot built using Streamlit, Groq GPT-OSS-120B, and SQLite. The application provides users with a conversational interface to ask general healthcare-related questions, understand common medicines, and receive basic health information in a friendly and human-like manner.

🌐 Live Demo

🔗 Try the application here:
https://phk-healthcare-ai-assistant-m88xercqnl9uqdask6dmnd.streamlit.app/

## 📌 Project Overview

The goal of this project was to develop a healthcare-focused AI assistant capable of interacting with users in real time while maintaining personalized chat histories and secure user accounts.

Unlike a basic chatbot, this application supports user authentication, multiple conversations per user, persistent chat storage, conversation management, and context-aware responses powered by a Large Language Model (LLM).

The chatbot is designed to provide educational and informational healthcare guidance while avoiding medical diagnosis and prescription recommendations.

---

## 🚀 Features

### 🔐 User Authentication

* User Registration
* Secure Login System
* Password Hashing using bcrypt
* User-specific access to conversations

### 💬 AI-Powered Healthcare Chat

* Real-time interaction with users
* Powered by Groq API and GPT-OSS-120B
* Healthcare-focused system prompt
* Natural and conversational responses
* Maintains context throughout the conversation

### 📂 Conversation Management

* Create multiple chats
* Automatic chat title generation based on the first user message
* Rename chat titles manually
* Delete conversations
* Switch between previous conversations

### 🗄️ Persistent Chat History

* SQLite database integration
* Messages stored permanently
* User-specific conversation storage
* Chat history available after logging in again

### 👥 Multi-User Support

* Each user has a separate account
* Users can only access their own conversations
* Conversation data is isolated between users

---

## 🏗️ System Architecture

The application follows a structured database design:

```text
Users
  │
  ├── Conversations
  │       │
  │       └── Messages
```

### Database Tables

#### Users Table

Stores user account information.

```sql
id
username
password
```

#### Conversations Table

Stores conversation metadata for each user.

```sql
id
user_id
title
created_at
```

#### Chats Table

Stores all messages belonging to a conversation.

```sql
id
conversation_id
role
message
created_at
```

This structure allows multiple users to maintain multiple independent conversations while preserving complete chat history.

---

## ⚙️ How the Project Works

### Step 1: User Authentication

Users register using a username and password.

Passwords are securely hashed using bcrypt before being stored in the database.

During login:

* Username is verified.
* Password hash is checked.
* User session is created.

---

### Step 2: Conversation Creation

After logging in:

* A new conversation can be created.
* Each conversation receives a unique Conversation ID.
* Conversations are linked to the logged-in user.

---

### Step 3: Chat Interaction

When a user sends a message:

1. The message is displayed in the Streamlit chat interface.
2. The message is stored in SQLite.
3. Previous conversation history is loaded.
4. The complete conversation context is sent to GPT-OSS-120B through the Groq API.
5. The AI response is generated.
6. The response is displayed and stored in the database.

---

### Step 4: Conversation Management

Users can:

* Create new chats
* Rename existing chats
* Delete chats
* Access previous conversations

Conversation titles are automatically generated from the first user query and can later be edited manually.

---

## 🛠️ Technologies Used

### Frontend

* Streamlit

### Backend

* Python

### Database

* SQLite

### Authentication

* bcrypt

### AI Model

* GPT-OSS-120B

### LLM Provider

* Groq API

### Environment Management

* python-dotenv

---

## 📁 Project Structure

```text
Healthcare-AI-Assistant/
│
├── app.py
├── database.py
├── requirements.txt
├── .gitignore
├── .env
├── healthcare_chat.db
│
└── README.md
```

---

## 🔒 Security Measures

* Passwords are hashed using bcrypt.
* API keys are stored using environment variables.
* Sensitive files are excluded using .gitignore.
* User conversations are isolated through user-specific database relationships.

---

## ▶️ Installation and Setup

### Clone Repository

```bash
git clone <repository-url>
cd healthcare-ai-assistant
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create .env File

```env
GROQ_API_KEY=your_groq_api_key_here
```

### Run Application

```bash
streamlit run app.py
```

---

## 🎯 Future Improvements

* PDF export of conversations
* Voice-based interaction
* Medical knowledge base integration (RAG)
* Symptom history tracking
* Doctor appointment recommendations
* Telegram and WhatsApp integration
* Cloud database support
* Admin dashboard and analytics

---

## 📚 Learning Outcomes

Through this project, I gained hands-on experience in:

* Building AI-powered applications
* Integrating Large Language Models (LLMs)
* Database design and management
* User authentication systems
* Session management in Streamlit
* API integration
* Secure password handling
* Multi-user application development
* Conversation management systems

---

## 👨‍💻 Author

Hari Krishna

B.Tech Computer Science Engineering
Indian Institute of Information Technology Jabalpur (IIIT Jabalpur)

Passionate about Artificial Intelligence, Machine Learning, Data Science, and Full-Stack Development.
"""
