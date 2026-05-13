import streamlit as st

st.title("Smart AI Chatbot")

question = st.text_input("Ask something")

if st.button("Answer"):

    q = question.lower()

    if "hello" in q:
        st.write("Hello User")

    elif "ai" in q:
        st.write("AI means Artificial Intelligence")

    elif "python" in q:
        st.write("Python is used for AI and automation")

    elif "who are you" in q:
        st.write("I am your AI assistant")

    elif "how are you" in q:
        st.write("I am doing great")

    elif "bye" in q:
        st.write("Goodbye")

    else:
        st.write("Sorry, I am still learning...")
