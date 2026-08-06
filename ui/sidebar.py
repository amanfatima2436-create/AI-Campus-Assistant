import streamlit as st


def render_sidebar():

    with st.sidebar:

        st.title("🎓 AI Campus")

        st.markdown("---")

        st.subheader("👩 Developer")

        st.write("**Aman Fatima**")

        st.caption("BS Software Engineering")

        st.caption("Riphah International University")

        st.markdown("---")

        st.subheader("💬 Topics")

        st.markdown("""
- 🎓 Admissions
- 📄 Documents
- 🏠 Hostel
- 💰 Scholarships
- 📅 Academic Calendar
""")

        st.markdown("---")

        if st.button("🗑 Clear Chat"):

            st.session_state.messages = []

            st.rerun()