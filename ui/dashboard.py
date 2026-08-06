import streamlit as st


def render_dashboard():

    st.subheader("📊 Dashboard")

    st.markdown("""
<div class="dashboard-card">
<h4>📄 Documents</h4>
<h2>6</h2>
</div>
""", unsafe_allow_html=True)

    st.markdown(f"""
<div class="dashboard-card">
<h4>💬 Questions</h4>
<h2>{len(st.session_state.messages)//2}</h2>
</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="dashboard-card">
<h4>🤖 Assistant</h4>
<h2 style="color:#22c55e;">Online</h2>
</div>
""", unsafe_allow_html=True)

    st.markdown("---")

    st.success("Knowledge Base Connected")

    st.info("Gemini API Active")