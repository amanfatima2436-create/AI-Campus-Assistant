import streamlit as st
from src.chatbot.chatbot import ask_chatbot

# -----------------------------
# Page Config
# -----------------------------

st.set_page_config(
    page_title="AI Campus Assistant",
    page_icon="🎓",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# CSS
# -----------------------------

st.markdown("""
<style>

.stApp{
    background:#0F172A;
}

section[data-testid="stSidebar"]{
    background:#111827;
}

.main .block-container{
    padding-top:35px;
    max-width:900px;
}

h1{
    color:white;
    text-align:center;
}

.subtitle{
    text-align:center;
    color:#CBD5E1;
    font-size:20px;
    margin-bottom:30px;
}

.stTextInput input{
    background:#1E293B !important;
    color:white !important;
}

.stButton button{
    background:#2563EB;
    color:white;
    border:none;
    border-radius:10px;
    width:100%;
    height:45px;
}

.stButton button:hover{
    background:#1D4ED8;
    color:white;
}

.user-message{
    background:#2563EB;
    color:white;
    padding:18px;
    border-radius:18px;
    margin-top:20px;
    margin-bottom:12px;
    font-size:17px;
}

.ai-message{
    background:#1E293B;
    color:white;
    padding:18px;
    border-radius:18px;
    margin-bottom:20px;
    font-size:17px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.markdown(
        """
        <h2 style="text-align:center;color:white;">
        🎓 AI Campus Assistant
        </h2>

        <p style="text-align:center;color:#BFC7D5;">
        Your smart assistant for university information.
        </p>
        """,
        unsafe_allow_html=True
    )

    if st.button("➕ New Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("---")

    st.markdown(
        """
        <div style="
            background:#1E293B;
            padding:20px;
            border-radius:15px;
        ">
        <h4 style="color:white;margin-bottom:10px;">
        👨‍💻 Developed By
        </h4>

        <p style="color:white;font-size:18px;font-weight:bold;">
        Aman Fatima
        </p>

        <p style="color:#CBD5E1;">
        Software Engineering Student
        </p>

        <p style="color:#60A5FA;font-size:14px;">
        Python • Streamlit • ChromaDB • Gemini
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.info(
        "⭐ Built with passion to make university information accessible for every student."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.caption("❤️ Thank you for using AI Campus Assistant!")

# -----------------------------
# Title
# -----------------------------

st.markdown("<h1>🎓 AI Campus Assistant</h1>", unsafe_allow_html=True)

st.markdown(
"""
<div class='subtitle'>
Welcome! Ask anything about admissions, scholarships, hostel facilities, fee structure, or university policies.
</div>
""",
unsafe_allow_html=True
)

# -----------------------------
# Chat History
# -----------------------------

for message in st.session_state.messages:

    if message["role"] == "user":

        st.markdown(
            f"""
            <div class="user-message">
            <b>👤 You</b><br><br>
            {message["content"]}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"""
            <div class="ai-message">
            <b>🤖 AI Campus Assistant</b><br><br>
            {message["content"]}
            </div>
            """,
            unsafe_allow_html=True
        )

# -----------------------------
# Input
# -----------------------------

question = st.text_input(
    "",
    placeholder="Ask anything about university admissions..."
)

if st.button("Send"):

    if question.strip():

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.spinner("Thinking..."):

            answer = ask_chatbot(question)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        st.rerun()