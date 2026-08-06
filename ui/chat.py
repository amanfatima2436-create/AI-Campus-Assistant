import streamlit as st

from src.chatbot.chatbot import ask_chatbot


def render_chat():

    for message in st.session_state.messages:

        avatar = "👩" if message["role"] == "user" else "🎓"

        with st.chat_message(
            message["role"],
            avatar=avatar
        ):
            if message["role"] == "user":

                st.markdown(
                    f"""
                    <div class="user-bubble">

            {message["content"]}

</div>
""",
        unsafe_allow_html=True
    )

            else:

                st.markdown(
        f"""
<div class="assistant-bubble">

{message["content"]}

</div>
""",
        unsafe_allow_html=True
    )

    if prompt := st.chat_input("Ask your question..."):

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message(
            "user",
            avatar="👩"
        ):
            st.markdown(prompt)

        with st.chat_message(
            "assistant",
            avatar="🎓"
        ):

            with st.spinner("🎓 AI Campus Assistant is thinking..."):

                answer = ask_chatbot(prompt)

                st.markdown(answer)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        st.rerun()