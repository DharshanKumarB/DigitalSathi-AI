import json
import os
import streamlit as st

def render_quiz(language):
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "quiz_questions.json")
    with open(data_path, "r", encoding="utf-8") as file:
        all_questions = json.load(file)
    questions = all_questions.get(language, all_questions["English"])

    if "quiz_answers" not in st.session_state or st.session_state.get("quiz_language") != language:
        st.session_state.quiz_answers = {}
        st.session_state.quiz_submitted = False
        st.session_state.quiz_language = language

    if st.session_state.quiz_submitted:
        score = sum(1 for i, q in enumerate(questions) if st.session_state.quiz_answers.get(i) == q["answer"])
        st.subheader(f"Your score: {score} / {len(questions)}")
        st.progress(score / len(questions))
        for i, q in enumerate(questions):
            selected = st.session_state.quiz_answers.get(i)
            if selected == q["answer"]:
                st.success(f"Q{i+1}: Correct. {q['explanation']}")
            else:
                st.error(f"Q{i+1}: Incorrect. Correct answer: {q['options'][q['answer']]}. {q['explanation']}")
        if st.button("Try again"):
            st.session_state.quiz_answers = {}
            st.session_state.quiz_submitted = False
            st.rerun()
        return

    st.write("Select one answer for each question, then submit your quiz.")
    for i, q in enumerate(questions):
        st.markdown(f"**{i+1}. {q['question']}**")
        choice = st.radio(
            f"Choose an answer for question {i+1}",
            q["options"],
            index=None,
            key=f"quiz_q_{language}_{i}",
            label_visibility="collapsed"
        )
        if choice is not None:
            st.session_state.quiz_answers[i] = q["options"].index(choice)

    if st.button("Submit quiz", type="primary"):
        if len(st.session_state.quiz_answers) != len(questions):
            st.warning("Please answer every question before submitting.")
        else:
            st.session_state.quiz_submitted = True
            st.rerun()
