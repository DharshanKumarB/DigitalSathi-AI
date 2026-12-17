import streamlit as st

def render_learning(language_content):
    for topic in language_content["topics"]:
        with st.expander(topic["title"], expanded=False):
            st.markdown(f"**Overview**\n\n{topic['summary']}")
            st.markdown(f"**Learn more**\n\n{topic['details']}")
            st.success(f"**Safety tip:** {topic['safety']}")
