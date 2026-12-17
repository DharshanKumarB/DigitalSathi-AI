import streamlit as st
from modules.chatbot import answer_question
from modules.learning import render_learning
from modules.quiz import render_quiz
from utils.language import LANGUAGES, load_language_content

st.set_page_config(page_title="DigitalSathi AI", page_icon="🌐", layout="centered")
st.title("🌐 DigitalSathi AI")
st.caption("Multilingual AI Tutor for Essential Digital Literacy and Online Safety")
st.info("A free educational prototype using Python keyword matching and locally stored multilingual content. No paid AI API is used.")

lang_label = st.sidebar.selectbox("Choose language / ಭಾಷೆ ಆಯ್ಕೆಮಾಡಿ / भाषा चुनें", list(LANGUAGES.keys()))
language = LANGUAGES[lang_label]
content = load_language_content(language)
page = st.sidebar.radio("Choose a module", [
    "🏠 Home",
    "💬 Multilingual Digital Literacy Tutor",
    "📚 Digital Skills and Online Safety Learning",
    "📝 Digital Literacy Quiz and Assessment"
])

if page == "🏠 Home":
    st.header("Learn digital skills in your language")
    st.write(content["welcome"])
    st.subheader("Project modules")
    st.markdown("""
    1. **Multilingual AI Digital Literacy Tutor** – ask questions about basic digital topics.
    2. **Digital Skills and Online Safety Learning** – learn practical digital skills and safety habits.
    3. **Digital Literacy Quiz and Assessment** – test your understanding with multiple-choice questions.
    """)
    st.success(f"Selected language: {lang_label}")
    st.warning("Educational guidance only. For urgent cyber-fraud incidents in India, contact your bank immediately and report through cybercrime.gov.in or call 1930.")
elif page == "💬 Multilingual Digital Literacy Tutor":
    st.header("💬 Digital Literacy Tutor")
    st.write(content["welcome"])
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    for item in st.session_state.chat_history:
        with st.chat_message(item["role"]):
            st.markdown(item["text"])
    question = st.chat_input("Ask about computers, internet, email, passwords, phishing or payments...")
    if question:
        st.session_state.chat_history.append({"role":"user","text":question})
        response = answer_question(question, content)
        st.session_state.chat_history.append({"role":"assistant","text":response})
        st.rerun()
    if st.button("Clear conversation"):
        st.session_state.chat_history = []
        st.rerun()
elif page == "📚 Digital Skills and Online Safety Learning":
    st.header("📚 Digital Skills and Online Safety Learning")
    render_learning(content)
else:
    st.header("📝 Digital Literacy Quiz and Assessment")
    render_quiz(language)
